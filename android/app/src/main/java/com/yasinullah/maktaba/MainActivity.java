package com.yasinullah.maktaba;

import android.annotation.SuppressLint;
import android.app.Activity;
import android.content.ClipData;
import android.content.ClipboardManager;
import android.content.ContentValues;
import android.content.Context;
import android.content.Intent;
import android.graphics.Color;
import android.graphics.Typeface;
import android.net.ConnectivityManager;
import android.net.Network;
import android.net.NetworkCapabilities;
import android.net.Uri;
import android.os.Build;
import android.os.Bundle;
import android.os.Environment;
import android.os.Handler;
import android.os.Looper;
import android.provider.MediaStore;
import android.util.Base64;
import android.util.Log;
import android.view.Gravity;
import android.view.View;
import android.view.ViewGroup;
import android.view.Window;
import android.view.WindowInsets;
import android.view.WindowInsetsController;
import android.view.WindowManager;
import android.webkit.CookieManager;
import android.webkit.JavascriptInterface;
import android.webkit.MimeTypeMap;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.ValueCallback;
import android.webkit.WebChromeClient;
import android.webkit.WebResourceError;
import android.webkit.WebResourceRequest;
import android.webkit.WebResourceResponse;
import android.webkit.WebSettings;
import android.webkit.WebView;
import android.webkit.WebViewClient;
import android.widget.Button;
import android.widget.FrameLayout;
import android.widget.LinearLayout;
import android.widget.ScrollView;
import android.widget.TextView;
import android.widget.Toast;

import org.json.JSONObject;

import java.io.ByteArrayInputStream;
import java.io.File;
import java.io.FileOutputStream;
import java.io.OutputStream;
import java.io.InputStream;
import java.util.HashMap;
import java.util.Map;

public class MainActivity extends Activity {

    private static final String ASSET_HOST = "appassets.androidplatform.net";
    private static final String TAG = "Maktaba";

    private FrameLayout rootLayout;
    private WebView webView;
    private static final int REQ_FILE_CHOOSER = 4711;
    private ValueCallback<Uri[]> filePathCallback;
    private boolean backPressedOnce = false;
    private int coldStartRetries = 0;
    private boolean showingErrorPage = false;
    private final Handler uiHandler = new Handler(Looper.getMainLooper());

    private boolean isBundled() {
        return "bundled".equals(BuildConfig.FLAVOR);
    }

    private String startUrl() {
        if (isBundled()) {
            return "https://" + ASSET_HOST + "/assets/index.html";
        }
        return BuildConfig.START_URL;
    }

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        try {
            initApp(savedInstanceState);
        } catch (Throwable t) {
            Log.e(TAG, "startup failed", t);
            try {
                showNativeError("Startup Error", t == null ? "unknown" : Log.getStackTraceString(t));
            } catch (Throwable ignored) {
            }
        }
    }

    @SuppressLint("SetJavaScriptEnabled")
    private void initApp(Bundle savedInstanceState) {
        rootLayout = new FrameLayout(this);
        rootLayout.setBackgroundColor(0xFFF3F6F4);
        setContentView(rootLayout);

        webView = new WebView(this);
        rootLayout.addView(webView, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));

        WebSettings s = webView.getSettings();
        s.setJavaScriptEnabled(true);
        s.setDomStorageEnabled(true);
        s.setDatabaseEnabled(true);
        s.setMediaPlaybackRequiresUserGesture(false);
        s.setCacheMode(WebSettings.LOAD_DEFAULT);
        s.setAllowFileAccess(false);
        s.setAllowContentAccess(false);
        s.setAllowFileAccessFromFileURLs(false);
        s.setAllowUniversalAccessFromFileURLs(false);
        s.setTextZoom(100);

        try {
            CookieManager cm = CookieManager.getInstance();
            cm.setAcceptCookie(true);
            cm.setAcceptThirdPartyCookies(webView, true);
        } catch (Throwable ignored) {
        }

        webView.addJavascriptInterface(new Bridge(), "MaktabaApp");

        webView.setWebViewClient(new WebViewClient() {
            @Override
            public WebResourceResponse shouldInterceptRequest(WebView view, WebResourceRequest request) {
                Uri url = request.getUrl();
                if (ASSET_HOST.equals(url.getHost())) {
                    return serveAsset(url);
                }
                return null;
            }

            @Override
            public boolean shouldOverrideUrlLoading(WebView view, WebResourceRequest request) {
                return openExternally(request.getUrl());
            }

            @Override
            public void onPageFinished(WebView view, String url) {
                super.onPageFinished(view, url);
                if (!showingErrorPage && url != null && !url.startsWith("data:") && !url.startsWith("about:")) {
                    coldStartRetries = 0;
                    if (!isBundled() && isNetworkAvailable()) {
                        try {
                            view.getSettings().setCacheMode(WebSettings.LOAD_DEFAULT);
                        } catch (Throwable ignored) {
                        }
                    }
                }
            }

            @Override
            public void onReceivedError(WebView view, WebResourceRequest request, WebResourceError error) {
                if (!request.isForMainFrame()) {
                    return;
                }
                int code = error == null ? -1 : error.getErrorCode();
                String desc = error == null ? "Unknown error" : String.valueOf(error.getDescription());
                if (!isBundled() && coldStartRetries < 2 && isRecoverableNetworkError(code)) {
                    coldStartRetries++;
                    try {
                        view.getSettings().setCacheMode(WebSettings.LOAD_CACHE_ELSE_NETWORK);
                    } catch (Throwable ignored) {
                    }
                    long delay = coldStartRetries == 1 ? 350L : 900L;
                    uiHandler.postDelayed(new Runnable() {
                        @Override
                        public void run() {
                            if (webView != null) {
                                showingErrorPage = false;
                                webView.loadUrl(startUrl());
                            }
                        }
                    }, delay);
                    return;
                }
                showErrorPage(desc);
            }

            @Override
            public boolean onRenderProcessGone(WebView view, RenderProcessGoneDetail detail) {
                recreate();
                return true;
            }
        });
        webView.setWebChromeClient(new WebChromeClient() {
            @Override
            public boolean onShowFileChooser(WebView view, ValueCallback<Uri[]> callback, FileChooserParams params) {
                if (filePathCallback != null) {
                    filePathCallback.onReceiveValue(null);
                }
                filePathCallback = callback;
                try {
                    startActivityForResult(params.createIntent(), REQ_FILE_CHOOSER);
                } catch (Throwable t) {
                    filePathCallback = null;
                    return false;
                }
                return true;
            }
        });

        applyCacheModeForNetwork();
        if (savedInstanceState != null) {
            webView.restoreState(savedInstanceState);
        } else {
            showingErrorPage = false;
            webView.loadUrl(startUrl());
        }

        rootLayout.post(new Runnable() {
            @Override
            public void run() {
                try {
                    hideSystemBars();
                } catch (Throwable ignored) {
                }
            }
        });

        rootLayout.setOnApplyWindowInsetsListener(new View.OnApplyWindowInsetsListener() {
            @Override
            public WindowInsets onApplyWindowInsets(View v, WindowInsets insets) {
                v.setPadding(0, 0, 0, keyboardInset(insets));
                return insets;
            }
        });
    }

    private boolean openExternally(Uri uri) {
        if (uri == null) return true;
        String scheme = uri.getScheme();
        String host = uri.getHost();
        if ("about".equals(scheme) || "data".equals(scheme) || "blob".equals(scheme)) return false;
        if (host != null) {
            if (ASSET_HOST.equals(host)) return false;
            if (!isBundled()) {
                Uri start = Uri.parse(BuildConfig.START_URL);
                String path = uri.getPath() == null ? "" : uri.getPath();
                String startPath = start.getPath() == null ? "" : start.getPath();
                if (host.equals(start.getHost()) && path.startsWith(startPath)) return false;
            }
        }
        try {
            Intent intent = new Intent(Intent.ACTION_VIEW, uri);
            intent.addCategory(Intent.CATEGORY_BROWSABLE);
            startActivity(intent);
        } catch (Throwable ignored) {
        }
        return true;
    }

    @Override
    protected void onActivityResult(int requestCode, int resultCode, Intent data) {
        if (requestCode == REQ_FILE_CHOOSER) {
            if (filePathCallback != null) {
                Uri[] result = null;
                try {
                    result = WebChromeClient.FileChooserParams.parseResult(resultCode, data);
                } catch (Throwable ignored) {
                }
                filePathCallback.onReceiveValue(result);
                filePathCallback = null;
            }
            return;
        }
        super.onActivityResult(requestCode, resultCode, data);
    }

    private void saveToDownloads(String name, String mime, String text) {
        try {
            saveBytes(name, mime, (text == null ? "" : text).getBytes("UTF-8"));
        } catch (Throwable t) {
            toastOnUi("Could not save file");
        }
    }

    private void saveBytes(String name, String mime, byte[] bytes) {
        String safe = (name == null || name.length() == 0) ? "maktaba.txt" : name.replaceAll("[\\\\/:*?\"<>|]", "_");
        String type = (mime == null || mime.length() == 0) ? "application/octet-stream" : mime;
        int semi = type.indexOf(';');
        if (semi > 0) type = type.substring(0, semi);
        String where;
        try {
            OutputStream os;
            if (Build.VERSION.SDK_INT >= 29) {
                ContentValues values = new ContentValues();
                values.put(MediaStore.Downloads.DISPLAY_NAME, safe);
                values.put(MediaStore.Downloads.MIME_TYPE, type);
                values.put(MediaStore.Downloads.RELATIVE_PATH, Environment.DIRECTORY_DOWNLOADS);
                Uri target = getContentResolver().insert(MediaStore.Downloads.EXTERNAL_CONTENT_URI, values);
                os = getContentResolver().openOutputStream(target);
                where = "Downloads";
            } else {
                File dir = getExternalFilesDir(Environment.DIRECTORY_DOWNLOADS);
                if (dir == null) dir = getFilesDir();
                dir.mkdirs();
                File out = new File(dir, safe);
                os = new FileOutputStream(out);
                where = out.getParent();
            }
            os.write(bytes);
            os.close();
        } catch (Throwable t) {
            toastOnUi("Could not save file");
            return;
        }
        toastOnUi("Saved to " + where + ": " + safe);
    }

    private void toastOnUi(final String message) {
        uiHandler.post(new Runnable() {
            @Override
            public void run() {
                try {
                    Toast.makeText(MainActivity.this, message, Toast.LENGTH_LONG).show();
                } catch (Throwable ignored) {
                }
            }
        });
    }

    private int keyboardInset(WindowInsets insets) {
        try {
            if (Build.VERSION.SDK_INT >= 30) {
                return insets.getInsets(WindowInsets.Type.ime()).bottom;
            }
            int b = insets.getSystemWindowInsetBottom();
            float dp = b / getResources().getDisplayMetrics().density;
            return dp > 120f ? b : 0;
        } catch (Throwable t) {
            return 0;
        }
    }

    private void hideSystemBars() {
        Window w = getWindow();
        if (w == null) return;
        if (Build.VERSION.SDK_INT >= 28) {
            WindowManager.LayoutParams lp = w.getAttributes();
            lp.layoutInDisplayCutoutMode = WindowManager.LayoutParams.LAYOUT_IN_DISPLAY_CUTOUT_MODE_SHORT_EDGES;
            w.setAttributes(lp);
        }
        if (Build.VERSION.SDK_INT >= 30) {
            w.setDecorFitsSystemWindows(false);
            WindowInsetsController c = w.getInsetsController();
            if (c != null) {
                c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
                c.hide(WindowInsets.Type.statusBars() | WindowInsets.Type.navigationBars());
            }
        } else {
            w.getDecorView().setSystemUiVisibility(
                    View.SYSTEM_UI_FLAG_IMMERSIVE_STICKY
                            | View.SYSTEM_UI_FLAG_FULLSCREEN
                            | View.SYSTEM_UI_FLAG_HIDE_NAVIGATION
                            | View.SYSTEM_UI_FLAG_LAYOUT_STABLE
                            | View.SYSTEM_UI_FLAG_LAYOUT_FULLSCREEN
                            | View.SYSTEM_UI_FLAG_LAYOUT_HIDE_NAVIGATION);
        }
    }

    private WebResourceResponse serveAsset(Uri uri) {
        String path = uri.getPath();
        if (path == null || path.length() == 0) path = "/";
        if (path.equals("/")) path = "/assets/index.html";
        String rel = path.startsWith("/assets/") ? path.substring("/assets/".length()) : path.substring(1);
        InputStream is = null;
        try {
            is = getAssets().open(rel);
            String ext = rel;
            int slash = ext.lastIndexOf('/');
            if (slash >= 0) ext = ext.substring(slash + 1);
            int dot = ext.lastIndexOf('.');
            ext = dot >= 0 ? ext.substring(dot + 1).toLowerCase() : "";
            String mime = guessMime(ext);
            String encoding = isTextMime(mime) ? "utf-8" : null;
            WebResourceResponse resp = new WebResourceResponse(mime, encoding, is);
            Map<String, String> headers = new HashMap<String, String>();
            headers.put("Cache-Control", isTextMime(mime) ? "no-cache" : "max-age=31536000");
            resp.setResponseHeaders(headers);
            return resp;
        } catch (Throwable t) {
            if (is != null) {
                try { is.close(); } catch (Exception ignored) { }
            }
            return notFound(rel);
        }
    }

    private WebResourceResponse notFound(String rel) {
        return new WebResourceResponse("text/plain", "utf-8", 404, "Not Found", null,
                new ByteArrayInputStream(("Not found: " + rel).getBytes()));
    }

    private String guessMime(String ext) {
        String m = MimeTypeMap.getSingleton().getMimeTypeFromExtension(ext);
        if (m != null) return m;
        if ("html".equals(ext) || "htm".equals(ext)) return "text/html";
        if ("json".equals(ext)) return "application/json";
        if ("js".equals(ext) || "mjs".equals(ext)) return "application/javascript";
        if ("svg".equals(ext)) return "image/svg+xml";
        if ("webp".equals(ext)) return "image/webp";
        if ("txt".equals(ext)) return "text/plain";
        if ("woff2".equals(ext)) return "font/woff2";
        if ("zip".equals(ext)) return "application/zip";
        return "application/octet-stream";
    }

    private boolean isTextMime(String mime) {
        if (mime == null) return false;
        return mime.startsWith("text/")
                || mime.contains("javascript")
                || mime.contains("json")
                || mime.contains("html")
                || mime.contains("svg+xml");
    }

    private boolean isNetworkAvailable() {
        try {
            ConnectivityManager cm = (ConnectivityManager) getSystemService(Context.CONNECTIVITY_SERVICE);
            if (cm == null) return false;
            Network network = cm.getActiveNetwork();
            if (network == null) return false;
            NetworkCapabilities caps = cm.getNetworkCapabilities(network);
            return caps != null && caps.hasCapability(NetworkCapabilities.NET_CAPABILITY_INTERNET);
        } catch (Throwable ignored) {
            return true;
        }
    }

    private void applyCacheModeForNetwork() {
        try {
            if (webView == null || isBundled()) return;
            webView.getSettings().setCacheMode(isNetworkAvailable()
                    ? WebSettings.LOAD_DEFAULT
                    : WebSettings.LOAD_CACHE_ELSE_NETWORK);
        } catch (Throwable ignored) {
        }
    }

    private boolean isRecoverableNetworkError(int code) {
        return code == WebViewClient.ERROR_HOST_LOOKUP
                || code == WebViewClient.ERROR_CONNECT
                || code == WebViewClient.ERROR_IO
                || code == WebViewClient.ERROR_TIMEOUT;
    }

    private void showErrorPage(String detail) {
        if (webView == null) return;
        showingErrorPage = true;
        try {
            StringBuilder sb = new StringBuilder();
            sb.append("<!DOCTYPE html><html><head><meta charset='utf-8'>")
                    .append("<meta name='viewport' content='width=device-width, initial-scale=1, viewport-fit=cover'>")
                    .append("<style>body{margin:0;font-family:sans-serif;background:#0d4e4a;color:#fff;")
                    .append("display:flex;align-items:center;justify-content:center;min-height:100vh}")
                    .append(".card{padding:28px;max-width:560px;text-align:center}")
                    .append("h1{font-size:22px;margin:0 0 12px}p{font-size:15px;opacity:.9;line-height:1.7}")
                    .append("button{margin-top:16px;padding:12px 24px;border:0;border-radius:12px;")
                    .append("font-size:15px;font-weight:700;cursor:pointer}")
                    .append(".retry{background:#fbbf24;color:#0d4e4a;margin:0 6px}")
                    .append(".copy{background:rgba(255,255,255,.14);color:#fff;margin:0 6px}</style></head>")
                    .append("<body><div class='card'><h1>&#9888;&#65039; Connection problem</h1>")
                    .append(isBundled()
                            ? "<p>The bundled library could not be loaded. Tap Retry, or reinstall the app.</p>"
                            : "<p>This app needs internet for the <b>first launch</b> so it can download and cache the library. Connect and tap Retry. After the first successful load it also works offline.</p>")
                    .append("<button class='retry' onclick=\"window.MaktabaApp.retry()\">Retry</button>")
                    .append("<button class='copy' onclick=\"window.MaktabaApp.copy(ERR)\">Copy Error</button>")
                    .append("</div>")
                    .append("<script>var ERR = ")
                    .append(JSONObject.quote(detail == null ? "" : detail))
                    .append(";</script></body></html>");
            webView.loadDataWithBaseURL(startUrl(), sb.toString(), "text/html", "utf-8", null);
        } catch (Throwable t) {
            Log.e(TAG, "error page failed", t);
        }
    }

    private void showNativeError(String title, String text) {
        if (rootLayout == null) {
            rootLayout = new FrameLayout(this);
            setContentView(rootLayout);
        }
        LinearLayout box = new LinearLayout(this);
        box.setOrientation(LinearLayout.VERTICAL);
        box.setBackgroundColor(0xFF0D4E4A);
        int pad = dp(24);
        box.setPadding(pad, pad, pad, pad);
        box.setGravity(Gravity.CENTER);

        TextView tvTitle = new TextView(this);
        tvTitle.setText(title);
        tvTitle.setTextColor(Color.WHITE);
        tvTitle.setTextSize(20);
        tvTitle.setTypeface(Typeface.DEFAULT_BOLD);
        tvTitle.setGravity(Gravity.CENTER);
        box.addView(tvTitle);

        TextView tvMsg = new TextView(this);
        tvMsg.setText(text == null ? "" : text);
        tvMsg.setTextColor(0xFFFFC7C7);
        tvMsg.setTextSize(12);
        tvMsg.setTypeface(Typeface.MONOSPACE);
        tvMsg.setTextIsSelectable(true);
        tvMsg.setPadding(0, dp(12), 0, dp(12));

        ScrollView sc = new ScrollView(this);
        sc.addView(tvMsg);
        LinearLayout.LayoutParams scLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, 0, 1f);
        scLp.topMargin = dp(12);
        scLp.bottomMargin = dp(12);
        box.addView(sc, scLp);

        LinearLayout buttons = new LinearLayout(this);
        buttons.setOrientation(LinearLayout.HORIZONTAL);
        buttons.setGravity(Gravity.CENTER);

        Button copy = new Button(this);
        copy.setText("Copy Error");
        copy.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                copyToClipboard(tvMsg.getText().toString());
            }
        });
        buttons.addView(copy);

        Button restart = new Button(this);
        restart.setText("Restart App");
        restart.setOnClickListener(new View.OnClickListener() {
            @Override
            public void onClick(View v) {
                recreate();
            }
        });
        LinearLayout.LayoutParams rLp = new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.WRAP_CONTENT, ViewGroup.LayoutParams.WRAP_CONTENT);
        rLp.leftMargin = dp(12);
        buttons.addView(restart, rLp);

        box.addView(buttons, new LinearLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.WRAP_CONTENT));

        rootLayout.addView(box, new FrameLayout.LayoutParams(
                ViewGroup.LayoutParams.MATCH_PARENT, ViewGroup.LayoutParams.MATCH_PARENT));
    }

    private void copyToClipboard(String text) {
        try {
            ClipboardManager cm = (ClipboardManager) getSystemService(Context.CLIPBOARD_SERVICE);
            cm.setPrimaryClip(ClipData.newPlainText("Maktaba error", text == null ? "" : text));
            Toast.makeText(this, "Error copied", Toast.LENGTH_SHORT).show();
        } catch (Throwable ignored) {
        }
    }

    private int dp(int v) {
        return Math.round(v * getResources().getDisplayMetrics().density);
    }

    private class Bridge {
        @JavascriptInterface
        public void saveFile(final String name, final String mime, final String text) {
            new Thread(new Runnable() {
                @Override
                public void run() {
                    saveToDownloads(name, mime, text);
                }
            }).start();
        }

        @JavascriptInterface
        public void saveBase64File(final String name, final String mime, final String base64) {
            new Thread(new Runnable() {
                @Override
                public void run() {
                    try {
                        byte[] bytes = Base64.decode(base64 == null ? "" : base64, Base64.DEFAULT);
                        saveBytes(name, mime, bytes);
                    } catch (Throwable t) {
                        toastOnUi("Could not save file");
                    }
                }
            }).start();
        }

        @JavascriptInterface
        public void retry() {
            uiHandler.post(new Runnable() {
                @Override
                public void run() {
                    try {
                        if (webView != null) {
                            coldStartRetries = 0;
                            showingErrorPage = false;
                            applyCacheModeForNetwork();
                            webView.loadUrl(startUrl());
                        }
                    } catch (Throwable ignored) {
                    }
                }
            });
        }

        @JavascriptInterface
        public void copy(String text) {
            uiHandler.post(new Runnable() {
                @Override
                public void run() {
                    copyToClipboard(text);
                }
            });
        }
    }

    @Override
    protected void onResume() {
        super.onResume();
        applyCacheModeForNetwork();
        try {
            hideSystemBars();
        } catch (Throwable ignored) {
        }
    }

    @Override
    protected void onDestroy() {
        uiHandler.removeCallbacksAndMessages(null);
        super.onDestroy();
    }

    @Override
    public void onWindowFocusChanged(boolean hasFocus) {
        super.onWindowFocusChanged(hasFocus);
        if (hasFocus) {
            try {
                hideSystemBars();
            } catch (Throwable ignored) {
            }
        }
    }

    @Override
    public void onBackPressed() {
        if (webView != null && webView.canGoBack()) {
            webView.goBack();
            return;
        }
        if (backPressedOnce) {
            finish();
        } else {
            backPressedOnce = true;
            Toast.makeText(this, "Press back again to exit", Toast.LENGTH_SHORT).show();
            uiHandler.postDelayed(new Runnable() {
                @Override
                public void run() {
                    backPressedOnce = false;
                }
            }, 2000);
        }
    }

    @Override
    protected void onSaveInstanceState(Bundle outState) {
        super.onSaveInstanceState(outState);
        if (webView != null) {
            webView.saveState(outState);
        }
    }
}
