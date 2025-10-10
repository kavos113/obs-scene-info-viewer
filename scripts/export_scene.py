import obspython as obs
import json
import requests

# --- グローバル変数 ---
api_url = "http://localhost:8080/scenes"
playlist = []
script_settings = None

# --- データ保存・読込 ---
def save_data(settings):
    global playlist
    obs.obs_data_set_string(settings, "playlist_json", json.dumps(playlist))

def load_data(settings):
    global playlist
    playlist_json = obs.obs_data_get_string(settings, "playlist_json")
    if playlist_json:
        try:
            playlist = json.loads(playlist_json)
        except json.JSONDecodeError:
            playlist = []
    else:
        playlist = []

# --- UIの再描画 ---
def repopulate_playlist_ui(props):
    playlist_prop = obs.obs_properties_get(props, "playlist")
    obs.obs_property_list_clear(playlist_prop)
    for i, item in enumerate(playlist):
        visibility = "表示" if item.get("visible", True) else "非表示"
        duration = item.get("duration", 5)
        label = f"{i+1}: {item['scene_name']} ({visibility}, {duration}秒)"
        obs.obs_property_list_add_string(playlist_prop, label, str(i))

# --- UIの定義 ---
def script_properties():
    props = obs.obs_properties_create()

    obs.obs_properties_add_text(props, "api_url", "POST先URL", obs.OBS_TEXT_DEFAULT)

    scene_group = obs.obs_properties_create()
    obs.obs_properties_add_group(props, "scene_management", "シーン管理", obs.OBS_GROUP_NORMAL, scene_group)
    scene_dropdown = obs.obs_properties_add_list(scene_group, "scene_selector", "シーンを選択", obs.OBS_COMBO_TYPE_LIST, obs.OBS_COMBO_FORMAT_STRING)
    obs.obs_properties_add_button(scene_group, "refresh_scenes_button", "リストを更新",
                                  lambda p,s: update_scene_list(obs.obs_properties_get(p, "scene_selector")))
    obs.obs_properties_add_button(scene_group, "add_button", "再生リストに追加", add_button_clicked)

    update_scene_list(scene_dropdown)

    obs.obs_properties_add_list(props, "playlist", "再生リスト", obs.OBS_COMBO_TYPE_LIST, obs.OBS_COMBO_FORMAT_STRING)
    obs.obs_properties_add_button(props, "remove_button", "選択を削除", remove_button_clicked)
    obs.obs_properties_add_button(props, "move_up_button", "上へ", move_up_button_clicked)
    obs.obs_properties_add_button(props, "move_down_button", "下へ", move_down_button_clicked)
    obs.obs_properties_add_bool(props, "item_visible", "表示/非表示")
    obs.obs_properties_add_int(props, "item_duration", "表示時間(秒)", 1, 3600, 1)
    obs.obs_properties_add_button(props, "update_item_button", "選択アイテムを更新", update_item_button_clicked)
    obs.obs_properties_add_button(props, "send_button", "再生リストをサーバーに送信", send_button_clicked)

    repopulate_playlist_ui(props)

    return props

# --- UIイベントのコールバック関数 ---
def add_button_clicked(props, prop):
    # ★修正点3: グローバル変数を参照
    if script_settings:
        scene_name = obs.obs_data_get_string(script_settings, "scene_selector")
        if scene_name:
            new_item = {"scene_name": scene_name, "visible": True, "duration": 5}
            playlist.append(new_item)
            save_data(script_settings)
            repopulate_playlist_ui(props)

def get_selected_index(settings):
    if settings:
        selected_val = obs.obs_data_get_string(settings, "playlist")
        if selected_val and selected_val.isdigit():
            return int(selected_val)
    return -1

def remove_button_clicked(props, prop):
    # ★修正点3: グローバル変数を参照
    idx = get_selected_index(script_settings)
    if 0 <= idx < len(playlist):
        playlist.pop(idx)
        save_data(script_settings)
        repopulate_playlist_ui(props)

def move_up_button_clicked(props, prop):
    # ★修正点3: グローバル変数を参照
    idx = get_selected_index(script_settings)
    if idx > 0 and idx < len(playlist):
        playlist[idx], playlist[idx-1] = playlist[idx-1], playlist[idx]
        save_data(script_settings)
        repopulate_playlist_ui(props)
        obs.obs_data_set_string(script_settings, "playlist", str(idx-1))

def move_down_button_clicked(props, prop):
    # ★修正点3: グローバル変数を参照
    idx = get_selected_index(script_settings)
    if idx >= 0 and idx < len(playlist) - 1:
        playlist[idx], playlist[idx+1] = playlist[idx+1], playlist[idx]
        save_data(script_settings)
        repopulate_playlist_ui(props)
        obs.obs_data_set_string(script_settings, "playlist", str(idx+1))

def update_item_button_clicked(props, prop):
    # ★修正点3: グローバル変数を参照
    idx = get_selected_index(script_settings)
    if 0 <= idx < len(playlist):
        is_visible = obs.obs_data_get_bool(script_settings, "item_visible")
        duration = obs.obs_data_get_int(script_settings, "item_duration")
        playlist[idx]["visible"] = is_visible
        playlist[idx]["duration"] = duration
        save_data(script_settings)
        repopulate_playlist_ui(props)
        obs.obs_data_set_string(script_settings, "playlist", str(idx))

def send_button_clicked(props, prop):
    print("再生リストをサーバーに送信します...")
    payload = {"playlist": playlist}
    try:
        response = requests.post(api_url, headers={'Content-Type': 'application/json'}, data=json.dumps(payload), timeout=10)
        response.raise_for_status()
        print(f"送信成功 (ステータスコード: {response.status_code})")
        print(f"応答: {response.text}")
    except requests.exceptions.RequestException as e:
        print(f"送信失敗: {e}")

# --- スクリプトのライフサイクル ---
def script_load(settings):
    load_data(settings)
    print("再生リスト管理スクリプトが読み込まれました。")

def script_update(settings):
    global api_url, script_settings
    script_settings = settings
    api_url = obs.obs_data_get_string(settings, "api_url")

    idx = get_selected_index(settings)
    if 0 <= idx < len(playlist):
        item = playlist[idx]
        obs.obs_data_set_bool(settings, "item_visible", item.get("visible", True))
        obs.obs_data_set_int(settings, "item_duration", item.get("duration", 5))

def script_defaults(settings):
    obs.obs_data_set_default_string(settings, "api_url", "http://localhost:3000/scenes")
    obs.obs_data_set_default_bool(settings, "item_visible", True)
    obs.obs_data_set_default_int(settings, "item_duration", 5)

def script_save(settings):
    save_data(settings)

def update_scene_list(prop):
    print("シーンリストを更新しています...")
    obs.obs_property_list_clear(prop)
    scenes = obs.obs_frontend_get_scenes()
    if scenes:
        count = 0
        for scene in scenes:
            name = obs.obs_source_get_name(scene)
            obs.obs_property_list_add_string(prop, name, name)
            count += 1
        obs.source_list_release(scenes)
        print(f"{count}件のシーンを読み込みました。")
    else:
        print("シーンが見つかりませんでした。")

def script_description():
    return """
    再生リストを自由に作成・編集し、サーバーに送信するスクリプト。
    リスト内のアイテムを選択してから、各種操作ボタンを押してください。
    """