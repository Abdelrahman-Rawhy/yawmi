package com.rawhy.onething;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.content.Context;
import android.content.Intent;
import android.os.Build;
import androidx.core.app.NotificationCompat;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** The running session in the notification bar. Android counts down by itself, so it keeps going when the app is closed. */
@CapacitorPlugin(name = "LiveTimer")
public class LiveTimer extends Plugin {
    private static final int ID = 7001;
    private static final String CH = "live";

    private NotificationManager nm() {
        return (NotificationManager) getContext().getSystemService(Context.NOTIFICATION_SERVICE);
    }

    @PluginMethod
    public void show(PluginCall call) {
        // optLong reads any kind of number; getDouble returns null for a time in milliseconds
        long end = call.getData().optLong("end", 0), until = call.getData().optLong("until", 0);
        long now = System.currentTimeMillis();
        if (end <= now) { nm().cancel(ID); call.resolve(); return; }
        long stop = until > now ? until : end;
        if (Build.VERSION.SDK_INT >= 26) {
            NotificationChannel c = new NotificationChannel(CH, "Running session", NotificationManager.IMPORTANCE_LOW);
            c.setShowBadge(false);
            c.setLockscreenVisibility(Notification.VISIBILITY_PUBLIC);
            nm().createNotificationChannel(c);
        }
        Intent open = new Intent(getContext(), MainActivity.class).addFlags(Intent.FLAG_ACTIVITY_NEW_TASK | Intent.FLAG_ACTIVITY_SINGLE_TOP);
        PendingIntent tap = PendingIntent.getActivity(getContext(), ID, open, PendingIntent.FLAG_UPDATE_CURRENT | PendingIntent.FLAG_IMMUTABLE);
        Notification n = new NotificationCompat.Builder(getContext(), CH)
            .setSmallIcon(R.drawable.ic_stat_one)
            .setContentTitle(call.getString("title", "One Thing"))
            .setContentText(call.getString("text", ""))
            .setWhen(end).setShowWhen(true)
            .setUsesChronometer(true).setChronometerCountDown(true)
            .setOngoing(true).setOnlyAlertOnce(true).setSilent(true)
            .setCategory(NotificationCompat.CATEGORY_STOPWATCH)
            .setVisibility(NotificationCompat.VISIBILITY_PUBLIC)
            .setTimeoutAfter(Math.max(1000, stop - now))
            .setContentIntent(tap).build();
        nm().notify(ID, n);
        SelfUpdate.prefs(getContext()).edit().putLong("sessionEnd", stop).apply();
        call.resolve();
    }

    @PluginMethod
    public void hide(PluginCall call) {
        SelfUpdate.prefs(getContext()).edit().putLong("sessionEnd", 0).apply();
        nm().cancel(ID);
        call.resolve();
    }
}
