import obspython as obs
import requests
import json

webhook_url = ""

def script_properties():
    props = obs.obs_properties_create()
    obs.obs_properties_add_text(props, "webhook_url", "Webhook URL", obs.OBS_TEXT_DEFAULT)
    return props

def script_update(settings):
    global webhook_url
    webhook_url = obs.obs_data_get_string(settings, "webhook_url")

def on_scene_changed(event):
    if event == obs.OBS_FRONTEND_EVENT_SCENE_CHANGED:
        current_scene_source = obs.obs_frontend_get_current_scene()
        scene_name = obs.obs_source_get_name(current_scene_source)
        obs.obs_source_release(current_scene_source)

        send_webhook(scene_name)

def send_webhook(scene_name):
    if not webhook_url:
        print("no webhook URL set")
        return

    headers = {
        'Content-Type': 'application/json',
    }

    payload = {
        'scene_name': scene_name,
    }

    try:
        response = requests.post(webhook_url, headers=headers, data=json.dumps(payload), timeout=5)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        print(f"Webhook error: {e}")

# --- スクリプトの読み込みと解放 ---
def script_load(settings):
    obs.obs_frontend_add_event_callback(on_scene_changed)

def script_description():
    return """
    シーンが変更されたときに指定したWebhook URLにPOSTリクエストを送信します。
    Pythonの 'requests' ライブラリが必要です。
    pip install requests
    """