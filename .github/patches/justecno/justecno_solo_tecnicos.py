#!/usr/bin/env python3
"""Soporte JUSTECNO: cambios que son solo de la app JUSTECNO Técnico.

Lo corre justecno_tecnicos.py (desde la carpeta de rustdesk ya descargada) solo cuando appname es
"JUSTECNO-Tecnico". Va en un archivo aparte porque justecno-actualizador no lo cuenta para la app de clientes:
cambiar algo aquí recompila solo las apps de técnicos (todo archivo con "solo_tecnicos" en el nombre).

  - Ajustes › General solo con el tema y el idioma: lo de conexiones, grabación, códec, portapapeles y
    atajos queda como viene (el técnico no lo cambia).

Falla a propósito si una versión nueva de RustDesk cambia las líneas donde se engancha.
"""
import os
import sys

AJUSTES = "flutter/lib/desktop/pages/desktop_setting_page.dart"
AJUSTES_GENERAL = ("        if (!isWeb) hwcodec(),\n"
                   "        if (!isWeb) audio(context),\n"
                   "        if (!isWeb) record(context),\n"
                   "        if (!isWeb) WaylandCard(),\n"
                   "        other(),\n"
                   "        if (!bind.isIncomingOnly()) keyboardShortcuts(),\n")


def ajustes_tecnico():
    """JUSTECNO Técnico: en Ajustes › General solo el tema y el idioma. Lo de conexiones, grabación, códec,
    portapapeles y atajos queda como viene (el técnico no lo cambia)."""
    if os.environ.get("appname") != "JUSTECNO-Tecnico" or not os.path.exists(AJUSTES):
        return
    t = open(AJUSTES, encoding="utf-8").read()
    if "Soporte JUSTECNO Técnico: solo el tema" in t:
        print("justecno_tecnicos: ajustes ya estaban")
        return
    if t.count(AJUSTES_GENERAL) != 1:
        sys.exit(f"justecno_tecnicos: no encontré la lista de Ajustes › General en {AJUSTES}")
    t = t.replace(AJUSTES_GENERAL, "        // Soporte JUSTECNO Técnico: solo el tema y el idioma\n")
    open(AJUSTES, "w", encoding="utf-8").write(t)
    print("justecno_tecnicos: Ajustes › General solo con tema e idioma")


if __name__ == "__main__":
    ajustes_tecnico()
