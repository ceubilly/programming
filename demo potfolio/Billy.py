from pathlib import Path
from urllib.parse import quote, urlparse

import flet as ft


BASE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = BASE_DIR / "assets"
CERTIFICATE_DIR = ASSETS_DIR / "certificates"

PROFILE_NAME = "Frans Immanuel"
PROFILE_ROLE = "Second-Year Mechanical Engineering Student | UNAM"
PROFILE_EMAIL = "fransimmanuel909@gmail.com"
PROFILE_GITHUB = "https://github.com/ceubilly"
UNAM_LOGO_SRC = "unam-logo.png"
PROFILE_PHOTO_SRC = "profile-photo.jpeg"
ABOUT_PHOTO_SRC = "Billy.jpeg"
APP_PORT = 8553

UNAM_RED = "#d71920"
UNAM_GOLD = "#f7b718"
UNAM_BLACK = "#030507"
UNAM_WHITE = "#fffaf2"
BG = "#05070b"
SURFACE = "#0b1018"
SURFACE_2 = "#111827"
SURFACE_3 = "#151b29"
INK = "#f8fbff"
STEEL = "#dce7ef"
MUTED = "#93a5b8"
LINE = "#273449"
GREEN = "#35d399"
BLUE = "#29b6f6"
CYAN = "#23d7ff"
VIOLET = "#8f7cff"


FALLBACK_CERTIFICATES = [
    ("MATLAB Onramp", "certificates/MATLAB Onramp.pdf"),
    ("Make and Manipulate Matrices", "certificates/Make and Manipulate Matrices.pdf"),
    ("Machine Learning Onramp", "certificates/Machine Learning Onramp.pdf"),
    ("Explore Data with MATLAB Plots", "certificates/Explore Data with MATLAB Plots.pdf"),
    (
        "Calculations with Vectors and Matrices",
        "certificates/Calculations with Vectors and Matrices.pdf",
    ),
]

VIDEO_EXTENSIONS = [".mp4", ".webm", ".ogg"]


def get_matlab_certificates():
    pdfs = sorted(CERTIFICATE_DIR.glob("*.pdf"), key=lambda path: path.name.lower())
    if not pdfs:
        return FALLBACK_CERTIFICATES
    return [(pdf.stem, f"certificates/{pdf.name}") for pdf in pdfs]


def get_project_videos():
    videos = []
    for ext in VIDEO_EXTENSIONS:
        videos.extend(sorted(ASSETS_DIR.glob(f"*{ext}"), key=lambda path: path.name.lower()))
    return [(video.name, video.name) for video in videos]


def main(page: ft.Page):
    page.title = "UNAM Mechanical Engineering Portfolio | Frans Immanuel"
    page.theme_mode = ft.ThemeMode.DARK
    page.theme = ft.Theme(color_scheme_seed=UNAM_RED)
    page.bgcolor = BG
    page.padding = 0
    page.spacing = 0
    page.window_min_width = 980
    page.window_min_height = 720

    active_key = "home"

    def show_message(message: str):
        page.snack_bar = ft.SnackBar(ft.Text(message), open=True)
        page.update()

    async def open_email(_):
        await page.launch_url(f"mailto:{PROFILE_EMAIL}")

    async def open_github(_):
        await page.launch_url(PROFILE_GITHUB)

    def asset_url(path: str):
        clean_path = quote(path.replace("\\", "/"), safe="/")
        page_url = getattr(page, "url", None)
        if page_url:
            parsed_url = urlparse(page_url)
            if parsed_url.scheme and parsed_url.netloc:
                scheme = {"ws": "http", "wss": "https"}.get(parsed_url.scheme, parsed_url.scheme)
                return f"{scheme}://{parsed_url.netloc}/{clean_path}"
        return f"/{clean_path}"

    def logo_mark(width=138, height=86):
        return ft.Container(
            width=width,
            height=height,
            alignment=ft.Alignment(0, 0),
            bgcolor="#ffffff",
            border_radius=8,
            padding=ft.Padding(left=10, top=8, right=10, bottom=8),
            border=ft.Border.all(1, ft.Colors.with_opacity(0.16, INK)),
            content=ft.Image(
                src=UNAM_LOGO_SRC,
                width=width - 20,
                height=height - 16,
                fit=ft.BoxFit.CONTAIN,
            ),
        )

    def image_slot(image_src: str, title: str, subtitle: str, width=238, height=278, icon=ft.Icons.PERSON, border_color=CYAN):
        photo_exists = (ASSETS_DIR / image_src).exists()
        photo_content = (
            ft.Image(
                src=image_src,
                width=width,
                height=height,
                fit=ft.BoxFit.COVER,
            )
            if photo_exists
            else ft.Column(
                [
                    ft.Icon(icon, color=border_color, size=62),
                    ft.Text(title, size=20, weight=ft.FontWeight.W_900, color=INK, text_align=ft.TextAlign.CENTER),
                    ft.Text(subtitle, size=13, color=MUTED, text_align=ft.TextAlign.CENTER),
                ],
                spacing=8,
                alignment=ft.MainAxisAlignment.CENTER,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            )
        )
        return ft.Container(
            width=width,
            height=height,
            alignment=ft.Alignment(0, 0),
            border_radius=8,
            border=ft.Border.all(1, ft.Colors.with_opacity(0.55, border_color)),
            bgcolor="#0c1420",
            content=photo_content,
        )

    def profile_photo_slot(width=238, height=278):
        return image_slot(
            PROFILE_PHOTO_SRC,
            "Profile Photo",
            "Ready for upload",
            width=width,
            height=height,
            icon=ft.Icons.PERSON,
            border_color=CYAN,
        )

    def about_photo_slot(width=300, height=340):
        return image_slot(
            ABOUT_PHOTO_SRC,
            "About Photo",
            "Ready for upload",
            width=width,
            height=height,
            icon=ft.Icons.ENGINEERING,
            border_color=UNAM_GOLD,
        )

    def title_block(title: str, subtitle: str):
        return ft.Column(
            [
                ft.Text(title, size=34, weight=ft.FontWeight.W_800, color=INK),
                ft.Text(subtitle, size=17, color=MUTED),
                ft.Container(
                    height=4,
                    width=170,
                    border_radius=8,
                    gradient=ft.LinearGradient(
                        colors=[CYAN, UNAM_RED, UNAM_GOLD],
                        begin=ft.Alignment(-1, 0),
                        end=ft.Alignment(1, 0),
                    ),
                ),
            ],
            spacing=8,
        )

    def card(content, padding=18, bgcolor=SURFACE_2):
        return ft.Card(
            elevation=0,
            bgcolor=ft.Colors.TRANSPARENT,
            content=ft.Container(
                content=content,
                padding=padding,
                bgcolor=bgcolor,
                border_radius=8,
                border=ft.Border.all(1, LINE),
            ),
        )

    def status_chip(text: str, color: str):
        return ft.Container(
            content=ft.Text(text, size=13, color=color, weight=ft.FontWeight.W_700),
            padding=ft.Padding(left=10, top=6, right=10, bottom=6),
            border_radius=8,
            bgcolor=ft.Colors.with_opacity(0.14, color),
            border=ft.Border.all(1, ft.Colors.with_opacity(0.34, color)),
        )

    def contact_button(label: str, icon: str, click_handler):
        return ft.FilledButton(
            label,
            icon=icon,
            on_click=click_handler,
            style=ft.ButtonStyle(
                bgcolor=UNAM_RED,
                color=UNAM_WHITE,
                shape=ft.RoundedRectangleBorder(radius=8),
                padding=ft.Padding(left=16, top=14, right=16, bottom=14),
            ),
        )

    def page_shell(controls):
        return ft.Column(
            controls,
            scroll=ft.ScrollMode.AUTO,
            expand=True,
            spacing=18,
        )

    def unam_student_banner():
        return ft.Container(
            padding=ft.Padding(left=18, top=16, right=18, bottom=16),
            border_radius=8,
            gradient=ft.LinearGradient(
                colors=["#0d1726", "#111827", "#1a1015"],
                begin=ft.Alignment(-1, -1),
                end=ft.Alignment(1, 1),
            ),
            border=ft.Border.all(1, LINE),
            content=ft.Row(
                [
                    logo_mark(152, 92),
                    ft.Column(
                        [
                            ft.Text("Frans Immanuel | UNAM Engineering Portfolio", size=25, weight=ft.FontWeight.W_900, color=INK),
                            ft.Text(
                                "Mechanical Engineering evidence, weekly progress, MATLAB learning, and project work in one clean portfolio.",
                                size=15,
                                color=STEEL,
                            ),
                            ft.Row(
                                [
                                    status_chip("UNAM", UNAM_RED),
                                    status_chip("Mechanical Engineering", CYAN),
                                    status_chip("Second Year", UNAM_GOLD),
                                ],
                                spacing=8,
                                wrap=True,
                            ),
                        ],
                        spacing=8,
                        expand=True,
                    ),
                ],
                spacing=16,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )

    mechanical_focus = [
        ("Machine Design", "shafts, gears, fasteners", ft.Icons.BUILD, UNAM_RED),
        ("Thermodynamics", "energy, heat, efficiency", ft.Icons.LOCAL_FIRE_DEPARTMENT, UNAM_GOLD),
        ("Materials", "stress, strain, failure", ft.Icons.SCIENCE, GREEN),
        ("Simulation", "model, plot, improve", ft.Icons.AUTO_GRAPH, BLUE),
    ]

    formula_cards = [
        ("Stress", "stress = F / A", "Checking whether a part can carry load safely."),
        ("Power", "P = T x omega", "Connecting torque, speed, and machine output."),
        ("Heat", "Q = m c DeltaT", "Estimating thermal energy in engineering systems."),
        ("Efficiency", "eta = useful out / input", "Comparing performance against losses."),
    ]

    timeline_entries = [
        (
            "Week 1: Project Setup and Role Planning",
            "Completed",
            "Set up the Python and Flet workspace, created the first portfolio structure, and planned how my individual evidence would connect to the 20-member team project.",
        ),
        (
            "Week 2: Flet Layout and Navigation",
            "Completed",
            "Practised Flet controls, arranged the navigation, and separated the portfolio into Home, About Me, Timeline, MATLAB, Blog, and GitHub evidence pages.",
        ),
        (
            "Week 3: Mechanical Engineering Content",
            "Completed",
            "Added engineering-focused ideas such as stress, power, heat transfer, efficiency, and cost calculation examples to connect programming with mechanical concepts.",
        ),
        (
            "Week 4: Core Framework Setup",
            "Completed",
            "Built the main application shell using Python and Flet, tested navigation between pages, and refined the structure so every assessment section has its own space.",
        ),
        (
            "Week 5: Documentation and Evidence Links",
            "Completed",
            "Prepared the GitHub evidence area, added contact information, organised MATLAB certificate PDFs, and wrote clearer descriptions of my individual contribution.",
        ),
        (
            "Week 6: Branding, Testing, and Final Polish",
            "In progress",
            "Applied UNAM colours and logo placement, connected uploaded MATLAB certificates, checked Flet compatibility, and improved the visual presentation.",
        ),
    ]

    home_page = page_shell(
        [
            unam_student_banner(),
            ft.Container(
                padding=ft.Padding(left=26, top=26, right=26, bottom=26),
                border_radius=8,
                border=ft.Border.all(1, LINE),
                gradient=ft.LinearGradient(
                    colors=["#0b111c", "#121827", "#1e1217"],
                    begin=ft.Alignment(-1, -1),
                    end=ft.Alignment(1, 1),
                ),
                content=ft.ResponsiveRow(
                    [
                        ft.Container(
                            col={"sm": 12, "md": 7},
                            content=ft.Column(
                                [
                                    ft.Row(
                                        [
                                            status_chip("UNAM Mechanical Engineering", CYAN),
                                            status_chip("Programming I Portfolio", UNAM_GOLD),
                                        ],
                                        spacing=8,
                                        wrap=True,
                                    ),
                                    ft.Text(
                                        "UNAM Mechanical Engineering Portfolio",
                                        size=44,
                                        weight=ft.FontWeight.W_900,
                                        color=INK,
                                    ),
                                    ft.Text(PROFILE_NAME, size=28, weight=ft.FontWeight.W_800, color=CYAN),
                                    ft.Text(PROFILE_ROLE, size=19, color=UNAM_GOLD, weight=ft.FontWeight.W_700),
                                    ft.Text(
                                        "Computer Programming I evidence showing weekly progress, MATLAB certificates, GitHub documentation, and mechanical engineering thinking.",
                                        size=18,
                                        color=STEEL,
                                    ),
                                    ft.Row(
                                        [
                                            contact_button("Email Me", ft.Icons.EMAIL, open_email),
                                            ft.OutlinedButton(
                                                "GitHub",
                                                icon=ft.Icons.CODE,
                                                on_click=open_github,
                                                style=ft.ButtonStyle(
                                                    color=CYAN,
                                                    shape=ft.RoundedRectangleBorder(radius=8),
                                                ),
                                            ),
                                            ft.OutlinedButton(
                                                "About Me",
                                                icon=ft.Icons.PERSON,
                                                on_click=lambda _: show_page("about"),
                                                style=ft.ButtonStyle(
                                                    color=INK,
                                                    shape=ft.RoundedRectangleBorder(radius=8),
                                                ),
                                            ),
                                        ],
                                        spacing=12,
                                        wrap=True,
                                    ),
                                ],
                                spacing=14,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 5},
                            content=ft.Column(
                                [
                                    profile_photo_slot(),
                                    card(
                                        ft.Column(
                                            [
                                                ft.Row(
                                                    [
                                                        ft.Icon(ft.Icons.SETTINGS, color=CYAN, size=36),
                                                        ft.Text("Engineering Focus Board", size=22, weight=ft.FontWeight.W_900, color=INK),
                                                    ],
                                                    spacing=10,
                                                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                                                ),
                                                ft.Text(
                                                    "Loads, energy, materials, motion, data, and documentation - presented through a clean Python interface with UNAM identity.",
                                                    color=STEEL,
                                                    size=16,
                                                ),
                                                ft.ResponsiveRow(
                                                    [
                                                        ft.Container(
                                                            col={"sm": 6, "md": 6},
                                                            content=ft.Container(
                                                                padding=12,
                                                                border_radius=8,
                                                                bgcolor=ft.Colors.with_opacity(0.12, color),
                                                                border=ft.Border.all(1, ft.Colors.with_opacity(0.30, color)),
                                                                content=ft.Column(
                                                                    [
                                                                        ft.Icon(icon, color=color, size=30),
                                                                        ft.Text(title, color=INK, weight=ft.FontWeight.W_800, size=15),
                                                                        ft.Text(detail, color=MUTED, size=12),
                                                                    ],
                                                                    spacing=5,
                                                                ),
                                                            ),
                                                        )
                                                        for title, detail, icon, color in mechanical_focus
                                                    ],
                                                    spacing=10,
                                                    run_spacing=10,
                                                ),
                                            ],
                                            spacing=14,
                                        ),
                                        bgcolor="#101a2a",
                                    ),
                                ],
                                spacing=14,
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),
                    ],
                    spacing=20,
                    run_spacing=18,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
            ),
            ft.ResponsiveRow(
                [
                    ft.Container(
                        col={"sm": 12, "md": 4},
                        content=card(
                            ft.Column(
                                [
                                    ft.Icon(ft.Icons.TIMELINE, color=UNAM_GOLD, size=42),
                                    ft.Text("Timeline", size=22, weight=ft.FontWeight.W_800, color=INK),
                                    ft.Text("Week 1 to Week 6 contribution log.", color=STEEL, size=16),
                                    ft.OutlinedButton("Open Timeline", icon=ft.Icons.OPEN_IN_NEW, on_click=lambda _: show_page("timeline")),
                                ],
                                spacing=10,
                            )
                        ),
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 4},
                        content=card(
                            ft.Column(
                                [
                                    ft.Icon(ft.Icons.PICTURE_AS_PDF, color=UNAM_RED, size=42),
                                    ft.Text("MATLAB Certificates", size=22, weight=ft.FontWeight.W_800, color=INK),
                                    ft.Text("Uploaded PDFs open from the certificate cards.", color=STEEL, size=16),
                                    ft.OutlinedButton("Open Certificates", icon=ft.Icons.SCHOOL, on_click=lambda _: show_page("matlab")),
                                ],
                                spacing=10,
                            )
                        ),
                    ),
                    ft.Container(
                        col={"sm": 12, "md": 4},
                        content=card(
                            ft.Column(
                                [
                                    ft.Icon(ft.Icons.CODE, color=UNAM_GOLD, size=42),
                                    ft.Text("GitHub", size=22, weight=ft.FontWeight.W_800, color=INK),
                                    ft.Text(PROFILE_GITHUB, color=STEEL, size=15),
                                    ft.OutlinedButton("Open GitHub", icon=ft.Icons.OPEN_IN_NEW, on_click=open_github),
                                ],
                                spacing=10,
                            )
                        ),
                    ),
                ],
                spacing=14,
                run_spacing=14,
            ),
        ]
    )

    about_page = page_shell(
        [
            unam_student_banner(),
            title_block("About Me", "A separate introduction to who I am and how I think."),
            card(
                ft.ResponsiveRow(
                    [
                        ft.Container(
                            col={"sm": 12, "md": 4},
                            content=ft.Column(
                                [about_photo_slot()],
                                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                        ),
                        ft.Container(
                            col={"sm": 12, "md": 8},
                            content=ft.Column(
                                [
                                    ft.Text(PROFILE_NAME, size=28, weight=ft.FontWeight.W_900, color=INK),
                                    ft.Text(PROFILE_ROLE, size=18, color=UNAM_GOLD),
                                    ft.Text(
                                        "I am a second-year Mechanical Engineering student at the University of Namibia with a strong interest in computer programming. I enjoy using code to make engineering work clearer: calculations can be checked, results can be displayed, and project progress can be documented in a way that is easy for other people to understand. Mechanical engineering teaches me to think about forces, energy, materials, systems, and design limits, while programming helps me turn those ideas into practical tools.",
                                        size=18,
                                        color=STEEL,
                                    ),
                                    ft.Text(
                                        "For this Computer Programming I portfolio, I am showing both sides of my learning: the engineering side, where formulas and systems matter, and the software side, where structure, navigation, evidence, and user experience matter. My goal is to become the kind of engineer who can solve technical problems and also build useful digital tools around them.",
                                        size=17,
                                        color=MUTED,
                                    ),
                                    ft.Row(
                                        [
                                            contact_button("Email", ft.Icons.EMAIL, open_email),
                                            ft.OutlinedButton("GitHub", icon=ft.Icons.CODE, on_click=open_github),
                                        ],
                                        spacing=12,
                                        wrap=True,
                                    ),
                                ],
                                spacing=14,
                            ),
                        ),
                    ],
                    spacing=14,
                    run_spacing=16,
                    vertical_alignment=ft.CrossAxisAlignment.CENTER,
                ),
                bgcolor=SURFACE_3,
            ),
            title_block("Mechanical Toolkit", "Engineering ideas I can connect to code."),
            ft.ResponsiveRow(
                [
                    ft.Container(
                        col={"sm": 12, "md": 6, "lg": 3},
                        content=card(
                            ft.Column(
                                [
                                    ft.Text(name, color=INK, size=20, weight=ft.FontWeight.W_800),
                                    ft.Container(
                                        content=ft.Text(formula, color=UNAM_GOLD, size=17, weight=ft.FontWeight.W_800),
                                        padding=10,
                                        bgcolor=UNAM_BLACK,
                                        border_radius=8,
                                        border=ft.Border.all(1, LINE),
                                    ),
                                    ft.Text(desc, color=MUTED, size=14),
                                ],
                                spacing=10,
                            )
                        ),
                    )
                    for name, formula, desc in formula_cards
                ],
                spacing=14,
                run_spacing=14,
            ),
        ]
    )

    timeline_page = page_shell(
        [
            unam_student_banner(),
            title_block(
                "Project Timeline & Weekly Log",
                "A visible Week 1 to Week 6 record of my individual contribution.",
            ),
            *[
                card(
                    ft.Column(
                        [
                            ft.Row(
                                [
                                    ft.Text(title, size=20, weight=ft.FontWeight.W_800, color=INK, expand=True),
                                    status_chip(status, GREEN if status == "Completed" else UNAM_GOLD),
                                ],
                                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                            ),
                            ft.Text(description, color=STEEL, size=16),
                        ],
                        spacing=10,
                    )
                )
                for title, status, description in timeline_entries
            ],
        ]
    )

    uploaded_certificates = get_matlab_certificates()
    project_videos = get_project_videos()

    matlab_page = page_shell(
        [
            unam_student_banner(),
            title_block(
                "MATLAB Achievement Hub",
                f"{len(uploaded_certificates)} uploaded PDF certificate(s) are connected below.",
            ),
            ft.ResponsiveRow(
                [
                    ft.Container(
                        col={"sm": 12, "md": 6, "lg": 4},
                        content=ft.Card(
                            elevation=0,
                            bgcolor=SURFACE_2,
                            content=ft.Container(
                                url=asset_url(pdf_path),
                                ink=True,
                                padding=18,
                                border_radius=8,
                                border=ft.Border.all(1, LINE),
                                content=ft.Column(
                                    [
                                        ft.Icon(ft.Icons.PICTURE_AS_PDF, color=UNAM_RED, size=46),
                                        ft.Text(course, size=20, weight=ft.FontWeight.W_800, color=INK, text_align=ft.TextAlign.CENTER),
                                        ft.Text("Open the uploaded PDF certificate.", size=14, color=STEEL, text_align=ft.TextAlign.CENTER),
                                        ft.Text(pdf_path, size=12, color=MUTED, text_align=ft.TextAlign.CENTER),
                                        ft.FilledButton(
                                            "Open Certificate",
                                            icon=ft.Icons.OPEN_IN_NEW,
                                            url=asset_url(pdf_path),
                                            style=ft.ButtonStyle(
                                                bgcolor=UNAM_RED,
                                                color=UNAM_WHITE,
                                                shape=ft.RoundedRectangleBorder(radius=8),
                                            ),
                                        ),
                                    ],
                                    spacing=10,
                                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                                ),
                            ),
                        ),
                    )
                    for course, pdf_path in uploaded_certificates
                ],
                spacing=14,
                run_spacing=14,
            ),
        ]
    )

    blog_page = page_shell(
        [
            unam_student_banner(),
            title_block(
                "Technical Blog: Confidence in Concepts",
                "Short explanations of programming ideas inside engineering calculations.",
            ),
            card(
                ft.Column(
                    [
                        ft.Text("Optimizing Cost in Engineering Design Modules", size=24, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(
                            "When writing calculations for material budgeting, the program must keep quantities, unit prices, transport costs, and overheads separate enough to audit. Good code makes the final number easier to explain, not just faster to calculate.",
                            size=16,
                            color=STEEL,
                        ),
                        ft.Container(
                            content=ft.Text(
                                "total_cost = sum(quantity * unit_price for each item) + overheads",
                                size=17,
                                weight=ft.FontWeight.W_800,
                                color=UNAM_GOLD,
                            ),
                            bgcolor=UNAM_BLACK,
                            padding=14,
                            border_radius=8,
                            border=ft.Border.all(1, LINE),
                            alignment=ft.Alignment(0, 0),
                        ),
                    ],
                    spacing=12,
                )
            ),
            card(
                ft.Column(
                    [
                        ft.Text("Why mechanical engineers should code", size=24, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(
                            "Programming helps turn repeated engineering work into reusable tools. A calculation for stress, power, or heat transfer can become an interface that catches mistakes, shows assumptions, and saves time during design reviews.",
                            size=16,
                            color=STEEL,
                        ),
                    ],
                    spacing=12,
                )
            ),
            card(
                ft.Column(
                    [
                        ft.Text("Project Demo Video", size=24, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(
                            "Watch the project explanation video to see what I built, why I built it, and how it connects to the team task.",
                            size=16,
                            color=STEEL,
                        ),
                        (ft.Row(
                            [
                                ft.FilledButton(
                                    "Watch Video",
                                    icon=ft.Icons.PLAY_CIRCLE_FILL,
                                    url=asset_url(video_path),
                                    style=ft.ButtonStyle(
                                        bgcolor=UNAM_RED,
                                        color=UNAM_WHITE,
                                        shape=ft.RoundedRectangleBorder(radius=8),
                                    ),
                                )
                                for _, video_path in project_videos
                            ],
                            spacing=12,
                            wrap=True,
                        )
                        if project_videos
                        else ft.Column(
                            [
                                ft.Text(
                                    "No project video file found yet. Put a file like project-demo.mp4 in the assets folder and restart the app.",
                                    size=16,
                                    color=MUTED,
                                ),
                                ft.Text(
                                    "The app serves video files from assets/ so the blog page can open it directly in the browser.",
                                    size=14,
                                    color=MUTED,
                                ),
                            ],
                            spacing=8,
                        ))
                    ],
                    spacing=14,
                )
            ),
            card(
                ft.Column(
                    [
                        ft.Text("Uploaded MATLAB Certificates", size=24, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(
                            "The MATLAB certificate PDFs are also available from the dedicated MATLAB page.",
                            size=16,
                            color=STEEL,
                        ),
                        ft.Row(
                            [
                                ft.FilledButton(
                                    "Open MATLAB Certificates",
                                    icon=ft.Icons.PICTURE_AS_PDF,
                                    on_click=lambda _: show_page("matlab"),
                                    style=ft.ButtonStyle(
                                        bgcolor=UNAM_RED,
                                        color=UNAM_WHITE,
                                        shape=ft.RoundedRectangleBorder(radius=8),
                                    ),
                                ),
                            ],
                            spacing=12,
                        ),
                    ],
                    spacing=14,
                )
            ),
        ]
    )

    github_page = page_shell(
        [
            unam_student_banner(),
            title_block(
                "GitHub Evidence & Documentation",
                "Verifiable proof of individual contributions within our 20-member team repository.",
            ),
            ft.Row(
                [
                    ft.ElevatedButton(
                        "View Pull Request Logs",
                        icon=ft.Icons.ACCOUNT_TREE,
                        on_click=lambda _: show_message("Pull request logs can be connected here."),
                    ),
                    ft.ElevatedButton(
                        "View Commit History",
                        icon=ft.Icons.HISTORY,
                        on_click=lambda _: show_message("Commit history can be connected here."),
                    ),
                    ft.OutlinedButton("Open GitHub", icon=ft.Icons.OPEN_IN_NEW, on_click=open_github),
                    ft.OutlinedButton("Email Frans", icon=ft.Icons.EMAIL, on_click=open_email),
                ],
                spacing=12,
                wrap=True,
            ),
            card(
                ft.Column(
                    [
                        ft.Text("Contact Details", size=22, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(f"Email: {PROFILE_EMAIL}", size=16, color=STEEL),
                        ft.Text(f"GitHub: {PROFILE_GITHUB}", size=16, color=STEEL),
                    ],
                    spacing=8,
                )
            ),
            card(
                ft.Column(
                    [
                        ft.Text("Impact Summary", size=22, weight=ft.FontWeight.W_800, color=INK),
                        ft.Text(
                            "My portfolio work focuses on making engineering calculations visible, testable, and easy to explain. The same habits matter in a team project: clear structure, readable code, evidence of progress, and user interfaces that help people understand what the program is doing.",
                            size=16,
                            color=STEEL,
                        ),
                    ],
                    spacing=10,
                )
            ),
        ]
    )

    pages = {
        "home": home_page,
        "about": about_page,
        "timeline": timeline_page,
        "matlab": matlab_page,
        "blog": blog_page,
        "github": github_page,
    }

    page_host = ft.Container(expand=True, content=home_page, bgcolor=BG)
    nav_buttons = {}

    def nav_style(is_active: bool):
        return ft.ButtonStyle(
            color=UNAM_WHITE if is_active else STEEL,
            bgcolor=ft.Colors.with_opacity(0.24, CYAN) if is_active else ft.Colors.TRANSPARENT,
            shape=ft.RoundedRectangleBorder(radius=8),
            text_style=ft.TextStyle(size=15, weight=ft.FontWeight.W_700),
            padding=ft.Padding(left=12, top=13, right=12, bottom=13),
        )

    def set_nav_styles():
        for key, button in nav_buttons.items():
            button.style = nav_style(key == active_key)

    def show_page(key: str):
        nonlocal active_key
        active_key = key
        page_host.content = pages[key]
        set_nav_styles()
        page.update()

    def make_nav(label: str, key: str, icon: str):
        button = ft.TextButton(
            label,
            icon=icon,
            style=nav_style(key == active_key),
            on_click=lambda _, page_key=key: show_page(page_key),
        )
        nav_buttons[key] = button
        return button

    nav_items = [
        ("Home", "home", ft.Icons.HOME),
        ("About Me", "about", ft.Icons.PERSON),
        ("Timeline", "timeline", ft.Icons.TIMELINE),
        ("MATLAB", "matlab", ft.Icons.SCHOOL),
        ("Blog", "blog", ft.Icons.BOOK),
        ("GitHub", "github", ft.Icons.CODE),
    ]

    sidebar = ft.Container(
        width=244,
        padding=ft.Padding(left=14, top=18, right=14, bottom=18),
        gradient=ft.LinearGradient(
            colors=["#07101b", "#0f1624", "#140f14"],
            begin=ft.Alignment(-1, -1),
            end=ft.Alignment(1, 1),
        ),
        content=ft.Column(
            [
                logo_mark(184, 112),
                ft.Text(PROFILE_NAME, size=18, weight=ft.FontWeight.W_900, color=INK, text_align=ft.TextAlign.CENTER),
                ft.Text("UNAM Mechanical Engineering", size=12, weight=ft.FontWeight.W_700, color=UNAM_GOLD, text_align=ft.TextAlign.CENTER),
                ft.Container(
                    height=3,
                    border_radius=8,
                    gradient=ft.LinearGradient(
                        colors=[UNAM_RED, UNAM_GOLD, CYAN],
                        begin=ft.Alignment(-1, 0),
                        end=ft.Alignment(1, 0),
                    ),
                ),
                *[make_nav(label, key, icon) for label, key, icon in nav_items],
            ],
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            spacing=8,
            scroll=ft.ScrollMode.AUTO,
        ),
    )

    page.add(
        ft.Container(
            expand=True,
            bgcolor=BG,
            content=ft.Row(
                [
                    sidebar,
                    ft.VerticalDivider(width=1, color=LINE),
                    ft.Container(
                        content=page_host,
                        expand=True,
                        padding=ft.Padding(left=26, top=24, right=26, bottom=24),
                    ),
                ],
                expand=True,
                spacing=0,
                vertical_alignment=ft.CrossAxisAlignment.STRETCH,
            ),
        )
    )


if __name__ == "__main__":
    print(f"Launching portfolio app from: {__file__}")
    ft.run(main, view=ft.AppView.WEB_BROWSER, port=APP_PORT, assets_dir=str(ASSETS_DIR))
