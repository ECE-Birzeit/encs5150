package edu.birzeit.encs5150.lostfound;

import android.content.pm.PackageManager;
import android.os.Build;
import android.os.Bundle;
import android.os.Handler;
import android.os.Looper;
import android.widget.TextView;

import androidx.appcompat.app.AppCompatActivity;

import java.io.BufferedReader;
import java.io.InputStream;
import java.io.InputStreamReader;
import java.net.HttpURLConnection;
import java.net.URL;
import java.util.concurrent.ExecutorService;
import java.util.concurrent.Executors;

public class MainActivity extends AppCompatActivity {

    // The emulator reaches your laptop at 10.0.2.2
    private static final String HEALTH_URL = "http://10.0.2.2:8080/api/health";
    private static final String LOCAL_NETWORK = "android.permission.ACCESS_LOCAL_NETWORK";

    private final ExecutorService executor = Executors.newSingleThreadExecutor();
    private final Handler mainHandler = new Handler(Looper.getMainLooper());
    private TextView textResult;

    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        textResult = findViewById(R.id.textResult);
        findViewById(R.id.buttonCheck).setOnClickListener(v -> checkConnection());
    }

    private void checkConnection() {
        // Android 17 blocks connections to your laptop until the user allows Nearby devices
        if (Build.VERSION.SDK_INT >= 37 && checkSelfPermission(LOCAL_NETWORK) != PackageManager.PERMISSION_GRANTED) {
            requestPermissions(new String[] {LOCAL_NETWORK}, 1);
            return;
        }
        textResult.setText("Checking...");
        executor.execute(() -> {
            String result = getHealth();
            mainHandler.post(() -> textResult.setText(result));
        });
    }

    @Override
    public void onRequestPermissionsResult(int requestCode, String[] permissions, int[] results) {
        super.onRequestPermissionsResult(requestCode, permissions, results);
        if (results.length > 0 && results[0] == PackageManager.PERMISSION_GRANTED) {
            checkConnection();
        } else {
            textResult.setText("Allow Nearby devices to reach the server.");
        }
    }

    /** Runs on the background thread. */
    private String getHealth() {
        try {
            HttpURLConnection conn = (HttpURLConnection) new URL(HEALTH_URL).openConnection();
            conn.setConnectTimeout(5000);
            conn.setReadTimeout(5000);
            int code = conn.getResponseCode();
            InputStream in = code < 400 ? conn.getInputStream() : conn.getErrorStream();
            StringBuilder body = new StringBuilder();
            try (BufferedReader reader = new BufferedReader(new InputStreamReader(in))) {
                String line;
                while ((line = reader.readLine()) != null) {
                    body.append(line);
                }
            }
            conn.disconnect();
            return "App: UP\nHTTP " + code + "\n" + body;
        } catch (Exception e) {
            return "App: UP\nServer: unreachable (" + e.getClass().getSimpleName() + ")";
        }
    }
}
