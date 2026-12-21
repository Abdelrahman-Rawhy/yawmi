package com.rawhy.onething;

import android.content.Context;
import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(LiveTimer.class);
        registerPlugin(Updater.class);
        super.onCreate(savedInstanceState);
        SelfUpdate.schedule(getApplicationContext());
    }

    @Override
    public void onResume() {
        super.onResume();
        SelfUpdate.foreground = true;
    }

    /** Leaving the app is a good moment to look for an update: at most once an hour. */
    @Override
    public void onStop() {
        super.onStop();
        SelfUpdate.foreground = false;
        final Context c = getApplicationContext();
        long now = System.currentTimeMillis();
        if (now - SelfUpdate.prefs(c).getLong("lastLook", 0) < 60 * 60 * 1000L) return;
        SelfUpdate.prefs(c).edit().putLong("lastLook", now).apply();
        new Thread(() -> SelfUpdate.runCheck(c)).start();
    }
}
