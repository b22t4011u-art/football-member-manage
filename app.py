import streamlit as st

# 📱 スマホアプリ化（PWA）および画面表示を前提とした初期設定
st.set_page_config(page_title="アメフト メンツ管理 アプリ", layout="wide", initial_sidebar_state="collapsed")

# 📱 ホーム画面追加時に完全に独立したスマホアプリの挙動にするCSS & JavaScript
st.markdown("""
<script>
    // ホーム画面追加時にスタンドアロン（アプリモード）で起動させる設定
    const metaCap = document.createElement('meta');
    metaCap.name = 'apple-mobile-web-app-capable';
    metaCap.content = 'yes';
    document.getElementsByTagName('head')[0].appendChild(metaCap);

    const metaStatus = document.createElement('meta');
    metaStatus.name = 'apple-mobile-web-app-status-bar-style';
    metaStatus.content = 'black-translucent';
    document.getElementsByTagName('head')[0].appendChild(metaStatus);
</script>
<style>
    /* 画面上部の余白を削ってスマホ画面を広く使う */
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
        padding-left: 0.5rem !important;
        padding-right: 0.5rem !important;
    }
    /* テーブル全体のスタイル */
    .football-table {
        width: 100%;
        border-collapse: collapse;
        font-family: 'Helvetica Neue', Arial, sans-serif;
        margin: 10px 0;
        table-layout: fixed; /* 列幅を完全に均等化（スマホでのズレ防止） */
    }
    /* 各マスのスタイル */
    .football-table td {
        border: 2px solid #D3D3D3 !important; /* image.pngのグレー格子線を再現 */
        text-align: center;
        vertical-align: middle;
        padding: 8px 2px !important;
        font-size: 15px;
        font-weight: bold;
        height: 60px;
        background-color: #FFFFFF;
    }
    /* ポジション名の小さなラベル */
    .pos-label {
        font-size: 10px;
        color: #666666;
        display: block;
        margin-bottom: 1px;
        font-weight: normal;
    }
    /* 通常稼働メンバー */
    .player-normal {
        color: #1E293B;
    }
    /* 変更メンバー（オレンジ太字＆薄いオレンジ背景） */
    .player-changed {
        color: #EA580C !important;
        background-color: #FFF7ED !important;
    }
    /* 空欄マス */
    .empty-cell {
        background-color: #FAFAFA;
    }
</style>
""", unsafe_allow_html=True)

st.title("🏈 リアルタイム・全ユニット連動アプリ")

# ==============================================================================
# 1. 選手データ初期化（マスターデータ）
# ==============================================================================
if 'players' not in st.session_state:
    st.session_state.players = {
        "斉藤": {"status": "稼働中", "OL": "LT", "D": "E左", "KC": "斉藤", "KR": "斉藤⑨", "PC": "斉藤", "PR1": "斉藤", "PR2": "斉藤", "FG": "斉藤", "FGR": "斉藤"},
        "けんき": {"status": "稼働中", "OL": "LG", "D": None, "KC": "けんき", "KR": None, "PC": "けんき", "PR1": None, "PR2": None, "FG": "けんき", "FGR": None},
        "琥博": {"status": "稼働中", "OL": "C", "D": "N", "KC": None, "KR": "琥博⑤", "PC": "琥博", "PR1": "琥博", "PR2": "琥博", "FG": "琥博", "FGR": "琥博"},
        "吉本": {"status": "稼働中", "OL": "RG", "D": "ILB", "KC": None, "KR": "吉本⑥", "PC": "吉本", "PR1": "吉本", "PR2": "吉本", "FG": None, "FGR": "吉本"},
        "修弘": {"status": "稼働中", "OL": "RT", "D": None, "KC": None, "KR": "修弘", "PC": None, "PR1": "修弘", "PR2": "修弘", "FG": None, "FGR": None},
        "一護": {"status": "稼働中", "OL": None, "D": None, "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": "一護", "FGR": None},
        "小寺澤": {"status": "稼働中", "OL": None, "D": None, "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": None},
        "脇尾": {"status": "稼働中", "OL": None, "D": "CB右", "KC": "脇尾", "KR": None, "PC": "脇尾", "PR1": "脇尾", "PR2": "脇尾", "FG": "脇尾", "FGR": "脇尾"},
        "高田": {"status": "稼働中", "OL": None, "D": "SF左", "KC": "SF", "KR": "高田⑦", "PC": "高田", "PR1": "高田", "PR2": "高田", "FG": "高田(H)", "FGR": "高田"},
        "村上": {"status": "稼働中", "OL": None, "D": "SF right", "KC": "村上", "KR": "村上", "PC": None, "PR1": "村上", "PR2": None, "FG": None, "FGR": "村上"},
        "市里": {"status": "稼働中", "OL": None, "D": None, "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": None},
        "福沢": {"status": "稼働中", "OL": None, "D": "E右", "KC": "福沢", "KR": "福沢③", "PC": "福沢", "PR1": "福沢", "PR2": "福沢", "FG": "福沢", "FGR": "福沢"},
        "大安": {"status": "稼働中", "OL": None, "D": "OLB右", "KC": "大安", "KR": "大安①", "PC": "大安", "PR1": "大安", "PR2": "大安", "FG": "大安", "FGR": "大安"},
        "柴原": {"status": "稼働中", "OL": None, "D": None, "KC": "柴原", "KR": "柴原⑧", "PC": "柴原", "PR1": None, "PR2": None, "FG": "柴原", "FGR": None},
        "光橋": {"status": "稼働中", "OL": None, "D": "DT", "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": "DT"},
        "加茂": {"status": "稼働中", "OL": None, "D": "OLB左", "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": "LB"},
        "心吾": {"status": "稼働中", "OL": None, "D": None, "KC": "心吾", "KR": "心吾④", "PC": "心吾", "PR1": None, "PR2": None, "FG": "心吾", "FGR": "心吾"},
        "宇賀": {"status": "稼働中", "OL": None, "D": "CB左", "KC": "宇賀", "KR": "宇賀", "PC": "宇賀", "PR1": "宇賀", "PR2": "宇賀", "FG": None, "FGR": "DB"},
        "げん": {"status": "稼働中", "OL": None, "D": None, "KC": "げん", "KR": "げん", "PC": None, "PR1": "げん", "PR2": "げん", "FG": None, "FGR": None},
        "慶太郎": {"status": "稼働中", "OL": None, "D": None, "KC": "慶太郎", "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": None},
        "湘栄": {"status": "サブ", "OL": None, "D": None, "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": None},
        "大晴": {"status": "サブ", "OL": None, "D": None, "KC": None, "KR": None, "PC": None, "PR1": None, "PR2": None, "FG": None, "FGR": None},
    }

# ==============================================================================
# 2. 🏥 選手ステータス管理（グラウンドでサクッとタップして切り替え可能）
# ==============================================================================
st.header("🏥 選手ステータス管理")
p_names = list(st.session_state.players.keys())
cols = st.columns(3) # スマホの幅を意識して3列で並べる
for idx, name in enumerate(p_names):
    with cols[idx % 3]:
        status_now = st.session_state.players[name]["status"]
        current_status = st.selectbox(
            f"{'🚨' if status_now == 'OUT' else '👤'} {name}", ["稼働中", "OUT"], 
            index=0 if status_now in ["稼働中", "サブ"] else 1, key=f"st_{name}"
        )
        if st.session_state.players[name]["status"] != current_status:
            st.session_state.players[name]["status"] = current_status
            st.rerun()

# 現在「稼働中」の選手のみをフィルタリング
active_players = {k: v for k, v in st.session_state.players.items() if v["status"] == "稼働中"}

# ==============================================================================
# 3. 🧠 各ユニットの自動交代・連動ロジック
# ==============================================================================
default_ol = {"LT": "斉藤", "LG": "けんき", "C": "琥博", "RG": "吉本", "RT": "修弘"}
default_skill = {"左外": "脇尾", "左内": "高田", "右内": "市里", "右外": "村上", "QB": "一護", "RB": "小寺澤"}
default_def = {"E左": "斉藤", "DT": "光橋", "N": "琥博", "E右": "福沢", "OLB左": "加茂", "ILB": "吉本", "OLB右": "大安", "CB左": "宇賀", "CB右": "脇尾", "SF左": "高田", "SF right": "村上"}

# 🏈 OFFENSE OLの交代判定
def get_ol_lineup():
    lineup = {"LT": "斉藤", "LG": "けんき", "C": "琥博", "RG": "吉本", "RT": "修弘", "case": "通常時"}
    saito, kenki, kohaku, yoshimoto, nobuhiro = "斉藤" in active_players, "けんき" in active_players, "琥博" in active_players, "吉本" in active_players, "修弘" in active_players
    if not saito and not nobuhiro: lineup.update({"LT": "福沢", "LG": "けんき", "C": "琥博", "RG": "吉本", "RT": "湘栄", "case": "G案"})
    elif not kenki and not yoshimoto: lineup.update({"LT": "斉藤", "LG": "大晴", "C": "琥博", "RG": "修弘", "RT": "福沢", "case": "F案"})
    elif not saito: lineup.update({"LT": "福沢", "LG": "けんき", "C": "琥博", "RG": "吉本", "RT": "修弘", "case": "A案"})
    elif not kenki: lineup.update({"LT": "斉藤", "LG": "大晴", "C": "琥博", "RG": "吉本", "RT": "修弘", "case": "B案"})
    elif not kohaku: lineup.update({"LT": "斉藤", "LG": "大晴", "C": "吉本", "RG": "けんき", "RT": "修弘", "case": "C案"})
    elif not yoshimoto: lineup.update({"LT": "斉藤", "LG": "大晴", "C": "琥博", "RG": "けんき", "RT": "修弘", "case": "D案"})
    elif not nobuhiro: lineup.update({"LT": "斉藤", "LG": "けんき", "C": "琥博", "RG": "吉本", "RT": "福沢", "case": "E案"})
    return lineup

# 🏈 OFFENSE バックス・レシの交代判定
def get_offense_skill_lineup():
    lineup = default_skill.copy()
    backups = [x for x in ["心吾", "宇賀", "げん", "慶太郎", "大安", "柴原"] if x in active_players]
    for pos, default_name in lineup.items():
        if default_name not in active_players:
            lineup[pos] = backups.pop(0) if backups else "❌"
    return lineup

# 🛡️ DEFENSE の交代判定
def get_def_lineup():
    lineup = default_def.copy()
    dl_pool = [x for x in ["けんき"] if x in active_players]
    lb_pool = [x for x in ["心吾", "けんき", "柴原", "大晴"] if x in active_players]
    sf_pool = [x for x in ["宇賀", "慶太郎", "大安"] if x in active_players]
    
    if "光橋" not in active_players:
        if dl_pool:
            lineup["DT"] = dl_pool.pop(0)
            if lineup["DT"] in lb_pool: lb_pool.remove(lineup["DT"])
        else: lineup["DT"] = "❌要調整"
    if "琥博" not in active_players:
        if dl_pool:
            lineup["N"] = dl_pool.pop(0)
            if lineup["N"] in lb_pool: lb_pool.remove(lineup["N"])
        elif lb_pool: lineup["N"] = lb_pool.pop(0)
        else: lineup["N"] = "❌要調整"
        
    if "斉藤" not in active_players: lineup["E左"] = "湘栄"
    if "福沢" not in active_players: lineup["E右"] = "湘栄"
    
    for pos in ["OLB左", "ILB", "OLB右"]:
        if lineup[pos] not in active_players: lineup[pos] = lb_pool.pop(0) if lb_pool else "❌要調整"
        
    if lineup["SF左"] not in active_players: lineup["SF左"] = sf_pool.pop(0) if sf_pool else "❌要調整"
    if lineup["SF right"] not in active_players: lineup["SF right"] = sf_pool.pop(0) if sf_pool else "❌要調整"
    return lineup

# 🦵 KICK ユニットの自動補充判定（11人になるようにサブから自動補填）
def get_kick_lineup(unit_key):
    lineup = []
    for name, p_data in st.session_state.players.items():
        if p_data.get(unit_key) and name in active_players:
            lineup.append(p_data[unit_key])
    backups = [x for x in ["湘栄", "大晴", "小寺澤", "市里"] if x in active_players]
    while len(lineup) < 11:
        if backups: lineup.append(f"{backups.pop(0)}")
        else: lineup.append("❌要調整")
    return lineup[:11]

# 計算実行
ol = get_ol_lineup()
skill = get_offense_skill_lineup()
d = get_def_lineup()

# HTMLテーブル用のセル生成関数（通常メンバーと変更メンバーを色分け）
def html_cell(player, default_player, pos_label=""):
    label_html = f"<span class='pos-label'>{pos_label}</span>" if pos_label else ""
    if player == "❌": return "<td class='player-changed'>❌<br>要調整</td>"
    elif not player: return "<td class='empty-cell'></td>"
    elif player != default_player: return f"<td class='player-changed'>{label_html}🔄 {player}</td>"
    else: return f"<td class='player-normal'>{label_html}{player}</td>"

# ==============================================================================
# 4. 📱 スマホ最適化 タブ画面表示エリア
# ==============================================================================
st.write("---")
tabs = st.tabs(["📊 OFFENSE", "🛡️ DEFENSE", "🏈 KICK"])

# ──────────────────────────────────────────────────────────────────────────────
# タブ1：OFFENSE（Excel格子状フォーメーションを完全再現）
# ──────────────────────────────────────────────────────────────────────────────
with tabs[0]:
    st.subheader(f"🏈 OFFENSE 配置 (自動判定: {ol['case']})")
    html_code = f"""
    <table class="football-table">
        <tr>
            {html_cell(skill["左外"], default_skill["左外"])}
            {html_cell("", "")}
            {html_cell(ol["LT"], default_ol["LT"], "LT")}
            {html_cell(ol["LG"], default_ol["LG"], "LG")}
            {html_cell(ol["C"],  default_ol["C"],  "C")}
            {html_cell(ol["RG"], default_ol["RG"], "RG")}
            {html_cell(ol["RT"], default_ol["RT"], "RT")}
            {html_cell("", "")}
            {html_cell(skill["右外"], default_skill["右外"])}
        </tr>
        <tr>
            {html_cell("", "")}
            {html_cell(skill["左内"], default_skill["左内"])}
            {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")}
            {html_cell(skill["右内"], default_skill["右内"])}
            {html_cell("", "")}
        </tr>
        <tr>
            {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")}
        </tr>
        <tr>
            {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")}
            {html_cell(skill["QB"], default_skill["QB"])}
            {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")}
        </tr>
        <tr>
            {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")} {html_cell("", "")}
            {html_cell(skill["RB"], default_skill["RB"])}
            {html_cell("", "")} {html_cell("", "")} {html_cell("", "")}
        </tr>
    </table>
    """
    st.markdown(html_code, unsafe_allow_html=True)
    st.caption("※ メッセンジャー：RB")

# ──────────────────────────────────────────────────────────────────────────────
# タブ2：DEFENSE（3-4配置のビジュアル図）
# ──────────────────────────────────────────────────────────────────────────────
with tabs[1]:
    st.subheader("🛡️ DEFENSE 3-4 配置図")
    def draw_position(pos, current_player, default_player):
        if current_player == "❌要調整": st.error(f"**{pos}**\n\n選手なし")
        elif current_player != default_player: st.warning(f"**{pos}**\n\n🔄 {current_player}")
        else: st.success(f"**{pos}**\n\n{current_player}")

    # SFのライン
    def_row1 = st.columns(5)
    with def_row1[1]: draw_position("SF左", d["SF左"], default_def["SF左"])
    with def_row1[3]: draw_position("SF右", d["SF right"], default_def["SF right"])
    st.write("")
    
    # LB / CBのライン
    def_row2 = st.columns(5)
    with def_row2[0]: draw_position("CB左", d["CB左"], default_def["CB左"])
    with def_row2[1]: draw_position("OLB左", d["OLB左"], default_def["OLB左"])
    with def_row2[2]: draw_position("ILB", d["ILB"], default_def["ILB"])
    with def_row2[3]: draw_position("OLB右", d["OLB右"], default_def["OLB右"])
    with def_row2[4]: draw_position("CB右", d["CB右"], default_def["CB右"])
    st.write("")
    
    # DLのライン
    def_row3 = st.columns(5)
    with def_row3[0]: draw_position("E左", d["E左"], default_def["E左"])
    with def_row3[1]: draw_position("DT", d["DT"], default_def["DT"])
    with def_row3[2]: draw_position("N", d["N"], default_def["N"])
    with def_row3[3]: draw_position("E右", d["E右"], default_def["E右"])

# ──────────────────────────────────────────────────────────────────────────────
# タブ3：KICK（スペシャルチーム6つの役割一覧が完全復活）
# ──────────────────────────────────────────────────────────────────────────────
with tabs[2]:
    st.subheader("🏈 キックユニット一覧（自動穴埋め連動）")
    
    k_cols = st.columns(3) # スマホでも見やすいように縦に3分割
    
    with k_cols[0]:
        st.markdown("### 🦵 KC (キックカバー)")
        for idx, p in enumerate(get_kick_lineup("KC"), 1): st.text(f"{idx}. {p}")
        st.markdown("---")
        st.markdown("### 🏈 KR (キレクトリ)")
        for idx, p in enumerate(get_kick_lineup("KR"), 1): st.text(f"{idx}. {p}")

    with k_cols[1]:
        st.markdown("### 🎯 PC (パントカバー)")
        for idx, p in enumerate(get_kick_lineup("PC"), 1): st.text(f"{idx}. {p}")
        st.markdown("---")
        st.markdown("### 🏃‍♂️ PR (パントリト観)")
        st.write("**PR1 ユニット**")
        for p in get_kick_lineup("PR1"): st.text(f"  ・ {p}")
        st.write("**PR2 ユニット**")
        for p in get_kick_lineup("PR2"): st.text(f"  ・ {p}")

    with k_cols[2]:
        st.markdown("### 🥅 FG (キック・TFP)")
        for idx, p in enumerate(get_kick_lineup("FG"), 1): st.text(f"{idx}. {p}")
        st.markdown("---")
        st.markdown("### 🚫 FGR (FGブロック)")
        for idx, p in enumerate(get_kick_lineup("FGR"), 1): st.text(f"{idx}. {p}")
