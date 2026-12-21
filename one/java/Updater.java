package com.rawhy.onething;

import com.getcapacitor.JSObject;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** Lets the page see if a newer version is out, and install it right now. */
@CapacitorPlugin(name = "Updater")
public class Updater extends Plugin {
    @PluginMethod
    public void check(PluginCall call) {
        new Thread(() -> {
            try {
                JSObject o = new JSObject();
                o.put("newer", SelfUpdate.latestApk() > SelfUpdate.installedCode(getContext()));
                call.resolve(o);
            } catch (Exception e) {
                call.reject("offline");
            }
        }).start();
    }

    @PluginMethod
    public void now(PluginCall call) {
        new Thread(() -> {
            try {
                SelfUpdate.download(getContext(), SelfUpdate.APK_URL, null);
                SelfUpdate.install(getContext());
                call.resolve();
            } catch (Exception e) {
                call.reject(String.valueOf(e.getMessage()));
            }
        }).start();
    }

    /** Update notifications follow the app's language. */
    @PluginMethod
    public void setLang(PluginCall call) {
        SelfUpdate.prefs(getContext()).edit().putBoolean("ar", Boolean.TRUE.equals(call.getBoolean("ar", false))).apply();
        call.resolve();
    }
}
