#!/bin/bash
# Installiert den Signal-Bot als Dienst (startet automatisch, auch nach Neustart)
set -e
INSTALL_ORDNER=/opt/signal-bot
BENUTZER=$(whoami)

echo ">> Pakete installieren ..."
sudo apt-get update -y -q
sudo apt-get install -y -q python3-venv
sudo timedatectl set-timezone Europe/Berlin

echo ">> Bot kopieren ..."
sudo mkdir -p "$INSTALL_ORDNER"
sudo cp signal_bot.py "$INSTALL_ORDNER/"
sudo chown -R "$BENUTZER" "$INSTALL_ORDNER"
python3 -m venv "$INSTALL_ORDNER/venv"
"$INSTALL_ORDNER/venv/bin/pip" install -q pandas

if [ ! -f "$INSTALL_ORDNER/.env" ]; then
cat > "$INSTALL_ORDNER/.env" <<EOF
NTFY_THEMA=
CAPITAL_API_KEY=
CAPITAL_LOGIN=
CAPITAL_API_PASSWORT=
CAPITAL_DEMO=nein
EOF
chmod 600 "$INSTALL_ORDNER/.env"
fi

sudo tee /etc/systemd/system/signal-bot.service > /dev/null <<EOF
[Unit]
Description=Signal-Bot
After=network-online.target

[Service]
User=$BENUTZER
WorkingDirectory=$INSTALL_ORDNER
EnvironmentFile=$INSTALL_ORDNER/.env
ExecStart=$INSTALL_ORDNER/venv/bin/python signal_bot.py
Restart=always
RestartSec=30

[Install]
WantedBy=multi-user.target
EOF

sudo systemctl daemon-reload
sudo systemctl enable signal-bot

echo ""
echo "Fertig! Jetzt Zugangsdaten eintragen mit:"
echo "   nano $INSTALL_ORDNER/.env"
echo "Danach starten mit:"
echo "   sudo systemctl restart signal-bot"
