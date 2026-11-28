package com.hamedaldahash.sukoon;

import android.os.Bundle;
import com.getcapacitor.BridgeActivity;

public class MainActivity extends BridgeActivity {
    @Override
    public void onCreate(Bundle savedInstanceState) {
        registerPlugin(SukoonPlaybackPlugin.class);
        super.onCreate(savedInstanceState);
    }
}
