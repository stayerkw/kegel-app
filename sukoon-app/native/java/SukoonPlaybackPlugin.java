package com.hamedaldahash.sukoon;

import android.content.Intent;
import androidx.core.content.ContextCompat;
import com.getcapacitor.Plugin;
import com.getcapacitor.PluginCall;
import com.getcapacitor.PluginMethod;
import com.getcapacitor.annotation.CapacitorPlugin;

/** يبقي الأصوات تعمل والشاشة مطفأة: يشغّل خدمة تشغيل وسائط في المقدمة ما دام في التطبيق صوت يعمل. */
@CapacitorPlugin(name = "SukoonPlayback")
public class SukoonPlaybackPlugin extends Plugin {
    @PluginMethod
    public void start(PluginCall call) {
        Intent i = new Intent(getContext(), SukoonService.class);
        i.putExtra("text", call.getString("text", "يعمل الآن"));
        try {
            ContextCompat.startForegroundService(getContext(), i);
            call.resolve();
        } catch (Exception e) {
            call.reject(String.valueOf(e.getMessage()));
        }
    }

    @PluginMethod
    public void stop(PluginCall call) {
        getContext().stopService(new Intent(getContext(), SukoonService.class));
        call.resolve();
    }
}
