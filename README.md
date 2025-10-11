# obs-scene-info-viewer

機能
- OBS上でシーンが変わったらserverにリクエスト→フロントエンドにwebsocketを送り，シーンリストが更新される

利用手順
- serverディレクトリで`go run main.go scene.go` or `docker compose up -d`を実行（localhost:8080にサーバーが立ちます）
- `./scripts/change_scene.py`をOBSのスクリプトで読み込み，「webhook URL」を`http://localhost:8080/scene/next` にする
- viewディレクトリで`pnpm dev`
- `http://localhost:8080/scenes` に対して以下のようなPOSTリクエストを送る（初期設定）

```json
[
  {
    "name": "Scene 1",
    "duration": 120,
    "is_show": true
  },
  {
    "name": "Scene 2",
    "duration": 90,
    "is_show": false
  }
]
```
- `name`: シーン名（OBSのシーン名と一致させる）
- `duration`: シーンの表示時間（秒）
- `is_show`: シーンチェンジャーに表示させるかどうか（grafanaのシーンはシーンチェンジャーには表示しない，など）
