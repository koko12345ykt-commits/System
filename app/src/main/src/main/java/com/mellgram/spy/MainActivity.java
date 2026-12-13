package com.mellgram.spy;

import android.app.Activity;
import android.os.Bundle;
import android.widget.TextView;

public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        TextView tv = new TextView(this);
        tv.setText("MELLGRAM установлен. Пожалуйста, разрешите доступ к уведомлениям в настройках.");
        tv.setTextSize(20);
        setContentView(tv);
    }
}
