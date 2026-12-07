
from flask import Flask, request, jsonify
import subprocess
from pathlib import Path

app = Flask(__name__)

BASE_DIR = Path(__file__).resolve().parent
INVENTORY = BASE_DIR / "inventory.ini"
PLAYBOOK = BASE_DIR / "nginx-recovery.yml"


@app.route('/alert', methods=['POST'])
def receive_alert():

    data = request.json or {}

    for alert in data.get('alerts', []):

        alert_name = alert.get('labels', {}).get('alertname')
        status = alert.get('status')

        if alert_name == "NginxServiceDown" and status == "firing":

            print("NGINX DOWN! Starting automatic recovery...")

            result = subprocess.run(
                [
                    "ansible-playbook",
                    "-i", str(INVENTORY),
                    str(PLAYBOOK)
                ],
                capture_output=True,
                text=True,
                timeout=120
            )

            print(result.stdout)

            if result.returncode == 0:
                print("NGINX RECOVERED SUCCESSFULLY!")
            else:
                print("RECOVERY FAILED!")
                print(result.stderr)

    return jsonify({"status": "processed"}), 200


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001)

