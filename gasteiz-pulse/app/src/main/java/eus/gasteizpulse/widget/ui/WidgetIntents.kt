package eus.gasteizpulse.widget.ui

import android.content.Context
import android.content.Intent
import android.net.Uri
import eus.gasteizpulse.data.settings.PulseModule
import eus.gasteizpulse.ui.MainActivity

/** Intent explícito con URI propia: cada módulo abre su pantalla (deep link). */
fun openIntent(context: Context, module: PulseModule): Intent =
    Intent(Intent.ACTION_VIEW, Uri.parse("gasteizpulse://open/${module.name.lowercase()}"))
        .setClass(context, MainActivity::class.java)
        .addFlags(Intent.FLAG_ACTIVITY_NEW_TASK or Intent.FLAG_ACTIVITY_CLEAR_TOP)
