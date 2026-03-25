"""
高校生探究FW大図鑑
～先輩たちのフィールドワーク体験談～

留学大図鑑（https://tobitate-mext.jasso.go.jp/zukan/）を参考に、
高校生の探究学習におけるフィールドワーク事例を検索・参照できるWebアプリ
"""

import streamlit as st
import json
from datetime import datetime
import random

# ページ設定
st.set_page_config(
    page_title="高校生探究FW大図鑑",
    page_icon="🔬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# カスタムCSS
st.markdown("""
<style>
    /* ヘッダースタイル */
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
    }
    .main-header h1 {
        font-size: 2.5rem;
        margin-bottom: 0.5rem;
    }
    .main-header p {
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    /* カードスタイル */
    .fw-card {
        background: white;
        border-radius: 12px;
        padding: 1.5rem;
        margin-bottom: 1rem;
        box-shadow: 0 2px 8px rgba(0,0,0,0.1);
        border-left: 4px solid #667eea;
        transition: transform 0.2s;
    }
    .fw-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 12px rgba(0,0,0,0.15);
    }
    
    /* タグスタイル */
    .tag {
        display: inline-block;
        background: #e8f0fe;
        color: #1a73e8;
        padding: 0.25rem 0.75rem;
        border-radius: 15px;
        font-size: 0.85rem;
        margin: 0.25rem;
    }
    .tag-subject {
        background: #fce8e6;
        color: #c5221f;
    }
    .tag-grade {
        background: #e6f4ea;
        color: #137333;
    }
    .tag-theme {
        background: #fff3e0;
        color: #e65100;
    }
    
    /* セクションヘッダー */
    .section-header {
        background: #f8f9fa;
        padding: 1rem 1.5rem;
        border-radius: 8px;
        margin: 1.5rem 0 1rem 0;
        border-left: 4px solid #667eea;
    }
    
    /* 統計カード */
    .stat-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 10px;
        text-align: center;
    }
    .stat-number {
        font-size: 2.5rem;
        font-weight: bold;
    }
    
    /* ボタンスタイル */
    .stButton>button {
        border-radius: 20px;
        padding: 0.5rem 2rem;
    }
    
    /* サイドバー */
    .css-1d391kg {
        background: #f8f9fa;
    }
    
    /* アコーディオン */
    .streamlit-expanderHeader {
        font-weight: 600;
        color: #333;
    }
</style>
""", unsafe_allow_html=True)

# サンプルデータ（実際のプロジェクトファイルから抽出した事例）
FW_DATA = [
    {
        "id": 1,
        "title": "人工呼吸器の仕組みを知ろう!!",
        "student_name": "高校1年生（医学部志望）",
        "school": "広島県内高校",
        "grade": "1年",
        "subject": ["保健", "総合探究"],
        "theme": ["医療", "チーム医療", "バイオデザイン"],
        "location": "きてみんさいラボ（広島市南区）",
        "partner": "広島大学バイオデザイン部門",
        "lecturer": "今田寛人先生（臨床工学技士）",
        "duration": "半日（13:00～16:30）",
        "date": "2026年2月14日",
        "summary": "臨床工学技士による人工呼吸器の仕組み講義と実機操作体験。呼吸生理学の基礎から、医療機器開発のバイオデザイン思考まで学ぶ。",
        "skills": [
            "呼吸生理の基礎理解", "医療機器の構造理解", "チーム医療への理解",
            "問題解決力", "イノベーション思考", "安全管理意識",
            "患者中心の視点", "観察力・記録力", "質問・対話能力",
            "キャリア理解", "倫理的思考", "表現・発信力"
        ],
        "program": [
            "【セッション①】人の呼吸と人工呼吸の違い（30分）",
            "【セッション②】人工呼吸器の仕組みと構造（40分）",
            "【セッション③】実機操作体験（50分）",
            "【セッション④】医療機器開発の視点＆キャリア（40分）"
        ],
        "preparation": [
            "志望理由メモ（なぜ医療職を目指すか）",
            "事前に調べた質問3つ以上",
            "フィールドワーク支援メモ印刷"
        ],
        "follow_up": [
            "KPT振り返りシート作成",
            "用語集作成（人工呼吸器、気道内圧、バイオデザイン等）",
            "STAR法による探究レポート作成"
        ],
        "tips": "講師に積極的に質問することで、より深い学びが得られます。面接対策としても有効です。",
        "keywords": ["人工呼吸器", "臨床工学技士", "バイオデザイン", "医療機器", "看護"],
        "image": "🏥"
    },
    {
        "id": 2,
        "title": "乗り物の空気抵抗実験",
        "student_name": "高校2年生",
        "school": "広島県内高校",
        "grade": "2年",
        "subject": ["理科（物理）", "総合探究"],
        "theme": ["物理", "スポーツ科学", "データ分析"],
        "location": "学校周辺・公園（野外実験）",
        "partner": "個人研究",
        "lecturer": "担当教諭",
        "duration": "複数日（データ収集）",
        "date": "通年",
        "summary": "自転車の乗車姿勢による空気抵抗の違いが走行タイムに与える影響を実験で調査。サイクルコンピューターとPythonでデータ分析。",
        "skills": [
            "実験計画立案", "データ収集・記録", "統計的分析",
            "Pythonプログラミング", "グラフ作成・可視化", "科学的考察",
            "安全管理", "仮説検証", "レポート作成"
        ],
        "program": [
            "コース選定と安全確認",
            "3つの姿勢設定（リラックス/前傾/エアロ）",
            "各姿勢で3回以上走行・タイム計測",
            "Pythonでデータ分析・グラフ化"
        ],
        "preparation": [
            "自転車の整備・安全確認",
            "サイクルコンピューターの設定",
            "計測コースの事前確認",
            "天候チェック"
        ],
        "follow_up": [
            "データのグラフ化（matplotlib）",
            "統計的有意差の検定",
            "考察レポート作成"
        ],
        "tips": "天候条件を揃えることで、より正確なデータが取れます。Google Colabを活用するとPython環境構築が簡単です。",
        "keywords": ["空気抵抗", "流体力学", "Python", "データ分析", "自転車"],
        "image": "🚴"
    },
    {
        "id": 3,
        "title": "ロボットリハビリ×モーションキャプチャー体験",
        "student_name": "高校2年生（医療系志望）",
        "school": "広島県内高校",
        "grade": "2年",
        "subject": ["保健", "情報", "総合探究"],
        "theme": ["医療", "ロボット工学", "AI", "リハビリテーション"],
        "location": "広島ロボケアセンター",
        "partner": "ロボケアセンター / CYBERDYNE",
        "lecturer": "施設スタッフ",
        "duration": "半日",
        "date": "要調整",
        "summary": "装着型サイボーグHAL®のトライアル体験と、スマホのモーションキャプチャーアプリを使った動作解析。ロボットリハビリの効果を数値化・可視化する。",
        "skills": [
            "医療ロボットの理解", "モーションキャプチャー技術",
            "動作分析・評価", "データの可視化", "医療倫理",
            "リハビリテーション理解", "テクノロジー活用"
        ],
        "program": [
            "導入：動作分析の重要性（10分）",
            "体験①：基準動作の撮影とアプリ解析（15分）",
            "体験②：HAL関連映像の解析（15分）",
            "まとめ：評価指標の議論（10分）"
        ],
        "preparation": [
            "モーションキャプチャーアプリのインストール",
            "HALの基礎知識調べ",
            "リハビリテーションの基礎用語"
        ],
        "follow_up": [
            "動作データの比較分析",
            "ロボットリハビリの効果評価レポート",
            "医療×テクノロジーの将来考察"
        ],
        "tips": "スマホアプリ「MOVE! - 3D Motion Analysis」や「Pose Analysis」が教育用途で使いやすいです。",
        "keywords": ["HAL", "ロボットリハビリ", "モーションキャプチャー", "CYBERDYNE", "動作解析"],
        "image": "🦿"
    },
    {
        "id": 4,
        "title": "大学研究室訪問：応用情報学ミニゼミ",
        "student_name": "高校1〜3年生",
        "school": "広島県内高校",
        "grade": "1〜3年",
        "subject": ["情報", "総合探究"],
        "theme": ["情報科学", "AI", "プログラミング", "大学連携"],
        "location": "県立広島大学",
        "partner": "県立広島大学 地域連携センター",
        "lecturer": "各研究室教員",
        "duration": "複数回（連続講座）",
        "date": "R7年度開催",
        "summary": "県立広島大学の研究室で学ぶ応用情報学。実際の研究環境で、AI・データサイエンス・プログラミングなどを体験的に学習。",
        "skills": [
            "研究活動の理解", "情報科学の基礎",
            "大学との連携", "キャリア探索",
            "専門家との対話", "学術的思考"
        ],
        "program": [
            "研究室紹介・研究内容説明",
            "実験・演習体験",
            "大学生・院生との交流",
            "進路相談"
        ],
        "preparation": [
            "興味ある研究分野の事前調査",
            "質問リスト作成",
            "大学案内の確認"
        ],
        "follow_up": [
            "研究室訪問レポート作成",
            "進路検討への反映",
            "継続的な研究テーマ探索"
        ],
        "tips": "公開講座として開催されるので、一般参加も可能です。進路選択の参考になります。",
        "keywords": ["大学連携", "研究室", "情報科学", "AI", "県立広島大学"],
        "image": "🎓"
    },
    {
        "id": 5,
        "title": "メタバース空間での教育アプリ制作",
        "student_name": "高校2〜3年生",
        "school": "広島県内高校",
        "grade": "2〜3年",
        "subject": ["情報", "総合探究", "美術"],
        "theme": ["メタバース", "VR/AR", "プログラミング", "3Dモデリング"],
        "location": "学校内 / オンライン",
        "partner": "Vket Cloud / 大学連携",
        "lecturer": "担当教諭 / 外部講師",
        "duration": "2〜3週間プロジェクト",
        "date": "通年",
        "summary": "VRoidで3Dキャラクターを作成し、Vket Cloudでミニ教育アプリを制作。メタバース空間での学習コンテンツ開発を体験。",
        "skills": [
            "3Dモデリング", "メタバース開発",
            "プロジェクト管理", "UI/UXデザイン",
            "チームワーク", "プレゼンテーション"
        ],
        "program": [
            "VRoidでのアバター作成（1週間）",
            "Vket Cloud基礎（1週間）",
            "教育アプリ設計・実装（1〜2週間）",
            "発表会"
        ],
        "preparation": [
            "VRoid Studioのインストール",
            "Vket Cloudアカウント作成",
            "教育コンテンツのアイデア出し"
        ],
        "follow_up": [
            "制作物のポートフォリオ化",
            "活動報告書への記載",
            "コンテスト応募検討"
        ],
        "tips": "広島市立大学情報科学部の活動報告書テーマとしてもマッチします。",
        "keywords": ["メタバース", "VRoid", "Vket Cloud", "3D", "教育アプリ"],
        "image": "🥽"
    },
    {
        "id": 6,
        "title": "職業講話：企業専門家による業界研究",
        "student_name": "高校1〜3年生",
        "school": "広島県内高校",
        "grade": "1〜3年",
        "subject": ["総合探究", "キャリア教育"],
        "theme": ["キャリア", "業界研究", "職業観"],
        "location": "学校 / 企業訪問",
        "partner": "地域企業",
        "lecturer": "企業担当者",
        "duration": "1〜2時間",
        "date": "通年",
        "summary": "企業の専門家を招いて、業界の実態・キャリアパス・求められるスキルについて学ぶ職業講話。",
        "skills": [
            "業界理解", "キャリアビジョン形成",
            "質問力", "メモ取り", "振り返り"
        ],
        "program": [
            "講師自己紹介・キャリアストーリー",
            "業界・職種の説明",
            "Q&Aセッション",
            "振り返りワーク"
        ],
        "preparation": [
            "講師の業界について事前調査",
            "質問を3つ以上準備",
            "自分のキャリアイメージ整理"
        ],
        "follow_up": [
            "振り返りシート記入",
            "感想レポート作成",
            "次の行動計画立案"
        ],
        "tips": "事前に業界研究をしておくと、より深い質問ができます。",
        "keywords": ["職業講話", "キャリア教育", "業界研究", "企業連携"],
        "image": "💼"
    }
]

# お悩み解決データ
TIPS_DATA = {
    "事前準備": [
        {"question": "フィールドワーク先が見つからない", "answer": "地域の大学、企業、NPO、自治体の公開イベントを活用しましょう。県立広島大学の公開講座や、広島大学のオープンキャンパスも有効です。"},
        {"question": "事前に何を調べればいい？", "answer": "訪問先の基本情報、専門用語、質問リスト（最低3つ）を準備しましょう。支援メモのフォーマットを活用すると効率的です。"},
        {"question": "保護者の説得方法", "answer": "目的・安全対策・期待される成果を明確に説明しましょう。修了証や活動報告書があると説得力が増します。"}
    ],
    "当日対応": [
        {"question": "質問が思いつかない", "answer": "「なぜ〇〇なのですか？」「どのようにして〇〇を決めましたか？」「もし〇〇だったら？」の3パターンを使いましょう。"},
        {"question": "メモの取り方がわからない", "answer": "キーワードと図解を中心に。完璧な文章より、あとで思い出せるヒントを残すことが大切です。"},
        {"question": "専門用語がわからない", "answer": "わからないことはその場で質問OK！「〇〇とは何ですか？」と聞くことも学びの一部です。"}
    ],
    "事後学習": [
        {"question": "レポートの書き方", "answer": "STAR法（Situation→Task→Action→Result）で構造化すると、面接対策にも使えます。"},
        {"question": "学んだことを活かすには", "answer": "KPT（Keep/Problem/Try）で振り返り、次のアクションプランを立てましょう。"},
        {"question": "ポートフォリオ化のコツ", "answer": "写真・データ・振り返りシート・修了証を整理し、活動の軌跡を残しましょう。"}
    ]
}

# 教科リスト
SUBJECTS = ["総合探究", "理科（物理）", "理科（化学）", "理科（生物）", "情報", "保健", "福祉", "美術", "家庭科"]

# テーマリスト
THEMES = ["医療", "ロボット工学", "AI", "データ分析", "環境", "地域課題", "キャリア", "メタバース", "プログラミング", "大学連携"]

# 学年リスト
GRADES = ["1年", "2年", "3年", "1〜3年"]


def main():
    # サイドバー
    with st.sidebar:
        st.image("https://via.placeholder.com/200x80?text=FW大図鑑", width=200)
        st.markdown("## 🔍 絞り込み検索")
        
        # キーワード検索
        search_keyword = st.text_input("🔎 キーワード検索", placeholder="例: 医療, AI, ロボット")
        
        # 教科フィルター
        selected_subjects = st.multiselect("📚 教科で絞り込み", SUBJECTS)
        
        # テーマフィルター
        selected_themes = st.multiselect("🏷️ テーマで絞り込み", THEMES)
        
        # 学年フィルター
        selected_grades = st.multiselect("🎓 学年で絞り込み", GRADES)
        
        st.markdown("---")
        st.markdown("### 📊 統計情報")
        col1, col2 = st.columns(2)
        with col1:
            st.metric("事例数", len(FW_DATA))
        with col2:
            st.metric("テーマ数", len(THEMES))
    
    # メインコンテンツ
    # ヘッダー
    st.markdown("""
    <div class="main-header">
        <h1>🔬 高校生探究FW大図鑑</h1>
        <p>～先輩たちのフィールドワーク体験談～</p>
        <p style="font-size: 0.9rem;">フィールドワークの計画・実践・振り返りをサポート！</p>
    </div>
    """, unsafe_allow_html=True)
    
    # タブ構成
    tab1, tab2, tab3, tab4 = st.tabs(["🏠 ホーム", "📖 事例を探す", "💡 お悩み解決", "📝 授業デザイン"])
    
    with tab1:
        home_page()
    
    with tab2:
        search_page(search_keyword, selected_subjects, selected_themes, selected_grades)
    
    with tab3:
        tips_page()
    
    with tab4:
        design_page()


def home_page():
    """ホームページ"""
    st.markdown("### 👋 はじめての方へ")
    st.info("""
    このサイトは、**高校生の探究学習におけるフィールドワーク（FW）事例**を集めたデータベースです。
    
    - 🏥 **企業・大学訪問**による体験型学習
    - 🔬 **実験・調査**による探究活動
    - 💼 **職業講話**によるキャリア教育
    
    先輩たちの体験談をもとに、計画の立て方や課題の解決方法を検索できます！
    """)
    
    # 人気のキーワード
    st.markdown("### 🔥 人気のキーワード")
    keywords = ["医療", "AI", "ロボット", "データ分析", "大学連携", "プログラミング", "メタバース", "キャリア"]
    cols = st.columns(4)
    for i, kw in enumerate(keywords):
        with cols[i % 4]:
            if st.button(f"🔖 {kw}", key=f"kw_{i}"):
                st.session_state['search_keyword'] = kw
    
    # 新着事例
    st.markdown("### 🆕 新着のFW事例")
    cols = st.columns(3)
    for i, fw in enumerate(FW_DATA[:3]):
        with cols[i]:
            st.markdown(f"""
            <div class="fw-card">
                <h4>{fw['image']} {fw['title']}</h4>
                <p style="color: #666; font-size: 0.9rem;">{fw['student_name']} | {fw['school']}</p>
                <p>{fw['summary'][:60]}...</p>
                <div>
                    {''.join([f'<span class="tag">{t}</span>' for t in fw['theme'][:3]])}
                </div>
            </div>
            """, unsafe_allow_html=True)
            if st.button("詳細を見る", key=f"home_{fw['id']}"):
                st.session_state['selected_fw'] = fw['id']
    
    # 教科から探す
    st.markdown("### 📚 教科から探す")
    subject_cols = st.columns(5)
    subject_icons = {"総合探究": "🔍", "理科（物理）": "⚡", "理科（生物）": "🧬", "情報": "💻", "保健": "🏥"}
    for i, (subj, icon) in enumerate(list(subject_icons.items())[:5]):
        with subject_cols[i]:
            count = sum(1 for fw in FW_DATA if subj in fw['subject'])
            st.markdown(f"""
            <div style="text-align: center; padding: 1rem; background: #f8f9fa; border-radius: 10px;">
                <div style="font-size: 2rem;">{icon}</div>
                <div style="font-weight: bold;">{subj}</div>
                <div style="color: #666;">{count}件</div>
            </div>
            """, unsafe_allow_html=True)


def search_page(keyword, subjects, themes, grades):
    """事例検索ページ"""
    st.markdown("### 📖 フィールドワーク事例を探す")
    
    # フィルタリング
    filtered_data = FW_DATA.copy()
    
    if keyword:
        filtered_data = [fw for fw in filtered_data if 
                        keyword.lower() in fw['title'].lower() or 
                        keyword.lower() in fw['summary'].lower() or
                        any(keyword.lower() in kw.lower() for kw in fw['keywords'])]
    
    if subjects:
        filtered_data = [fw for fw in filtered_data if any(s in fw['subject'] for s in subjects)]
    
    if themes:
        filtered_data = [fw for fw in filtered_data if any(t in fw['theme'] for t in themes)]
    
    if grades:
        filtered_data = [fw for fw in filtered_data if fw['grade'] in grades or fw['grade'] == "1〜3年"]
    
    st.markdown(f"**{len(filtered_data)}件** の事例が見つかりました")
    
    # 事例一覧
    for fw in filtered_data:
        with st.expander(f"{fw['image']} {fw['title']} ({fw['grade']})", expanded=False):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"**📍 実施場所:** {fw['location']}")
                st.markdown(f"**🤝 連携先:** {fw['partner']}")
                st.markdown(f"**👨‍🏫 講師:** {fw['lecturer']}")
                st.markdown(f"**⏰ 所要時間:** {fw['duration']}")
                st.markdown("---")
                st.markdown(f"**📝 概要:**")
                st.markdown(fw['summary'])
                
                st.markdown("**🎯 習得スキル:**")
                skills_html = " ".join([f'<span class="tag">{s}</span>' for s in fw['skills'][:6]])
                st.markdown(skills_html, unsafe_allow_html=True)
            
            with col2:
                st.markdown("**📚 対象教科:**")
                for s in fw['subject']:
                    st.markdown(f'<span class="tag tag-subject">{s}</span>', unsafe_allow_html=True)
                
                st.markdown("**🏷️ テーマ:**")
                for t in fw['theme']:
                    st.markdown(f'<span class="tag tag-theme">{t}</span>', unsafe_allow_html=True)
            
            # 詳細情報
            st.markdown("---")
            st.markdown("### 📋 プログラム内容")
            for i, prog in enumerate(fw['program'], 1):
                st.markdown(f"{i}. {prog}")
            
            col3, col4 = st.columns(2)
            with col3:
                st.markdown("### 📦 事前準備")
                for prep in fw['preparation']:
                    st.markdown(f"- {prep}")
            
            with col4:
                st.markdown("### 📊 事後学習")
                for fup in fw['follow_up']:
                    st.markdown(f"- {fup}")
            
            st.info(f"💡 **ヒント:** {fw['tips']}")


def tips_page():
    """お悩み解決ページ"""
    st.markdown("### 💡 先輩たちのお悩み解決集")
    st.markdown("フィールドワークでよくある悩みと解決法をチェック！")
    
    tabs = st.tabs(["📦 事前準備", "🎯 当日対応", "📝 事後学習"])
    
    for i, (category, tips) in enumerate(TIPS_DATA.items()):
        with tabs[i]:
            for tip in tips:
                with st.expander(f"❓ {tip['question']}"):
                    st.success(f"💡 {tip['answer']}")
    
    # よくある失敗と対策
    st.markdown("---")
    st.markdown("### ⚠️ よくある失敗と対策")
    
    failures = [
        {"fail": "質問を準備していなかった", "solution": "最低3つは事前に用意。「Why/How/What if」の視点で考える"},
        {"fail": "メモを取り忘れた", "solution": "支援メモのフォーマットを印刷して持参"},
        {"fail": "専門用語がわからず置いていかれた", "solution": "事前に基礎用語を調べる。当日は遠慮なく質問"},
        {"fail": "振り返りをしなかった", "solution": "当日中にKPT（Keep/Problem/Try）を記入"},
    ]
    
    cols = st.columns(2)
    for i, f in enumerate(failures):
        with cols[i % 2]:
            st.markdown(f"""
            <div style="background: #fff3e0; padding: 1rem; border-radius: 8px; margin-bottom: 1rem;">
                <p style="color: #e65100; font-weight: bold;">❌ {f['fail']}</p>
                <p style="color: #333;">✅ {f['solution']}</p>
            </div>
            """, unsafe_allow_html=True)


def design_page():
    """授業デザインページ"""
    st.markdown("### 📝 FW授業デザインツール")
    st.markdown("フィールドワークを含む探究授業を設計しましょう")
    
    # 基本設計
    st.markdown("#### Step 1: 基本情報")
    col1, col2 = st.columns(2)
    with col1:
        grade = st.selectbox("対象学年", ["1年", "2年", "3年"])
        subject = st.selectbox("教科", SUBJECTS)
    with col2:
        theme = st.selectbox("テーマ", THEMES)
        duration = st.selectbox("期間", ["1日", "1週間", "1ヶ月", "1学期"])
    
    # 4段階フロー
    st.markdown("#### Step 2: 探究の4ステップ設計")
    st.markdown("""
    <div style="display: flex; justify-content: space-between; margin: 1rem 0;">
        <div style="flex: 1; text-align: center; padding: 1rem; background: #e3f2fd; border-radius: 8px; margin: 0.25rem;">
            <div style="font-size: 1.5rem;">①</div>
            <div style="font-weight: bold;">事前調査と問いづくり</div>
        </div>
        <div style="flex: 1; text-align: center; padding: 1rem; background: #e8f5e9; border-radius: 8px; margin: 0.25rem;">
            <div style="font-size: 1.5rem;">②</div>
            <div style="font-weight: bold;">現地見学・インタビュー</div>
        </div>
        <div style="flex: 1; text-align: center; padding: 1rem; background: #fff3e0; border-radius: 8px; margin: 0.25rem;">
            <div style="font-size: 1.5rem;">③</div>
            <div style="font-weight: bold;">データとストーリー整理</div>
        </div>
        <div style="flex: 1; text-align: center; padding: 1rem; background: #fce4ec; border-radius: 8px; margin: 0.25rem;">
            <div style="font-size: 1.5rem;">④</div>
            <div style="font-weight: bold;">3Dモデル・動画で発信</div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 各ステップの詳細
    with st.expander("① 事前調査と問いづくり（1〜2週間）"):
        st.markdown("""
        - 📚 テーマに関する基礎知識のインプット
        - ❓ 「問い」の設定（Why/How/What if）
        - 📋 質問リストの作成
        - 🎯 仮説の設定
        """)
    
    with st.expander("② 現地見学・オンラインインタビュー（1日〜1週間）"):
        st.markdown("""
        - 🏢 フィールドワーク先との事前調整
        - 📝 支援メモの準備
        - 📸 記録（写真・動画・メモ）
        - 💬 専門家へのインタビュー
        """)
    
    with st.expander("③ データとストーリーの整理（1〜2週間）"):
        st.markdown("""
        - 📊 収集データの分析
        - 📈 Pythonでの可視化（matplotlib, pandas）
        - 📖 ストーリーボード作成
        - 🔄 KPT振り返り
        """)
    
    with st.expander("④ 3Dモデルや動画で発信（1〜2週間）"):
        st.markdown("""
        - 🎬 動画編集（Canva, Clipchamp等）
        - 🎮 3Dモデル作成（VRoid, Blender）
        - 🌐 メタバース空間での展示（Vket Cloud）
        - 📱 SNS/ポートフォリオでの発信
        """)
    
    # 支援ツールダウンロード
    st.markdown("---")
    st.markdown("#### 📥 支援ツールダウンロード")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("""
        <div style="background: #f0f4f8; padding: 1rem; border-radius: 8px; text-align: center;">
            <div style="font-size: 2rem;">📋</div>
            <div style="font-weight: bold;">FW支援メモ</div>
            <div style="font-size: 0.8rem; color: #666;">テンプレート</div>
        </div>
        """, unsafe_allow_html=True)
        st.download_button("ダウンロード", "支援メモテンプレート", file_name="fw_support_memo.txt")
    
    with col2:
        st.markdown("""
        <div style="background: #f0f4f8; padding: 1rem; border-radius: 8px; text-align: center;">
            <div style="font-size: 2rem;">📊</div>
            <div style="font-weight: bold;">KPT振り返りシート</div>
            <div style="font-size: 0.8rem; color: #666;">Keep/Problem/Try</div>
        </div>
        """, unsafe_allow_html=True)
        st.download_button("ダウンロード", "KPTテンプレート", file_name="kpt_sheet.txt", key="kpt")
    
    with col3:
        st.markdown("""
        <div style="background: #f0f4f8; padding: 1rem; border-radius: 8px; text-align: center;">
            <div style="font-size: 2rem;">✍️</div>
            <div style="font-weight: bold;">STAR法レポート</div>
            <div style="font-size: 0.8rem; color: #666;">探究レポート用</div>
        </div>
        """, unsafe_allow_html=True)
        st.download_button("ダウンロード", "STAR法テンプレート", file_name="star_report.txt", key="star")


if __name__ == "__main__":
    main()
