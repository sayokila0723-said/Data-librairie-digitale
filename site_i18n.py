# Services de la librairie digitale + textes de l'interface (fr / en / ar)

# Groupes de services : (id, icône, {fr,en,ar: titre}, {fr,en,ar: sous-titre})
SERVICE_GROUPS = [
    ("admin", "shield",
     {"fr": "Démarches administratives en ligne", "en": "Online administrative procedures", "ar": "الإجراءات الإدارية عبر الإنترنت"},
     {"fr": "Nous effectuons vos démarches sur les plateformes officielles, à votre place et sans erreur.",
      "en": "We handle your procedures on the official platforms for you, error-free.",
      "ar": "ننجز إجراءاتك على المنصات الرسمية نيابة عنك وبدون أخطاء."}),
    ("redaction", "pencil",
     {"fr": "Rédaction & bureautique", "en": "Writing & office work", "ar": "التحرير والأعمال المكتبية"},
     {"fr": "CV, lettres, saisie et mise en page de vos documents.",
      "en": "CVs, letters, typing and layout of your documents.",
      "ar": "السير الذاتية، الرسائل، الرقن وتنسيق الوثائق."}),
    ("print", "printer",
     {"fr": "Impression & reprographie", "en": "Printing & copying", "ar": "الطباعة والنسخ"},
     {"fr": "Photocopies, impressions, scans, reliure et plastification.",
      "en": "Photocopies, prints, scans, binding and laminating.",
      "ar": "النسخ، الطباعة، المسح الضوئي، التجليد والتغليف الحراري."}),
    ("digital", "monitor",
     {"fr": "Communication & digital", "en": "Communication & digital", "ar": "التواصل والخدمات الرقمية"},
     {"fr": "Cartes de visite, affiches, e-mails et comptes en ligne.",
      "en": "Business cards, posters, e-mails and online accounts.",
      "ar": "بطاقات الزيارة، الملصقات، البريد الإلكتروني والحسابات الرقمية."}),
]

# Services : (groupe, icône, prix FR, prix EN, prix AR, {fr,en,ar: (nom, description)}, vedette)
SERVICES = [
    ("admin", "home2", "120 Dhs", "120 Dhs", "120 درهم",
     {"fr": ("Titre de propriété (certificat foncier)", "Demande en ligne du certificat de propriété auprès de la Conservation foncière (ANCFCC), suivi et impression du document."),
      "en": ("Property title (land certificate)", "Online request for the property certificate from the Land Registry (ANCFCC), follow-up and printing of the document."),
      "ar": ("شهادة الملكية (الرسم العقاري)", "طلب شهادة الملكية عبر الإنترنت لدى المحافظة العقارية (ANCFCC)، مع التتبع وطباعة الوثيقة.")}, True),
    ("admin", "briefcase", "à partir de 200 Dhs", "from 200 Dhs", "ابتداءً من 200 درهم",
     {"fr": ("Dossier registre de commerce (RC)", "Préparation et vérification du dossier de création : statuts simplifiés, formulaires et pièces à fournir."),
      "en": ("Trade register (RC) file", "Preparation and checking of your company file: simplified statutes, forms and required documents."),
      "ar": ("ملف السجل التجاري (RC)", "تحضير ومراجعة ملف التأسيس: النظام الأساسي المبسط، الاستمارات والوثائق المطلوبة.")}, True),
    ("admin", "building", "100 Dhs + frais officiels", "100 Dhs + official fees", "100 درهم + الرسوم الرسمية",
     {"fr": ("Certificat négatif (OMPIC)", "Recherche de disponibilité du nom et dépôt de la demande en ligne pour votre future société."),
      "en": ("Negative certificate (OMPIC)", "Company-name availability check and online application for your future business."),
      "ar": ("الشهادة السلبية (OMPIC)", "البحث عن توفر الاسم التجاري وإيداع الطلب عبر الإنترنت لشركتك المستقبلية.")}, True),
    ("admin", "user", "150 Dhs", "150 Dhs", "150 درهم",
     {"fr": ("Inscription auto-entrepreneur", "Création de votre statut d'auto-entrepreneur en ligne et accompagnement jusqu'à l'attestation."),
      "en": ("Self-employed registration", "Online registration of your self-employed status, with support until you get the certificate."),
      "ar": ("التسجيل كمقاول ذاتي", "إنشاء صفة المقاول الذاتي عبر الإنترنت ومواكبتك حتى الحصول على الشهادة.")}, True),
    ("admin", "file", "30 Dhs", "30 Dhs", "30 درهم",
     {"fr": ("Extrait de casier judiciaire en ligne", "Demande sur la plateforme officielle et impression du document obtenu."),
      "en": ("Criminal record extract online", "Request on the official platform and printing of the document."),
      "ar": ("طلب السجل العدلي عبر الإنترنت", "تقديم الطلب على المنصة الرسمية وطباعة الوثيقة.")}, True),
    ("admin", "calendar", "20 Dhs", "20 Dhs", "20 درهم",
     {"fr": ("Rendez-vous passeport & CNIE", "Prise de rendez-vous en ligne et préparation des formulaires."),
      "en": ("Passport & ID card appointments", "Online appointment booking and form preparation."),
      "ar": ("موعد جواز السفر والبطاقة الوطنية", "حجز الموعد عبر الإنترنت وتحضير الاستمارات.")}, False),
    ("admin", "graduation", "20 Dhs", "20 Dhs", "20 درهم",
     {"fr": ("Inscriptions en ligne (bac, université, concours, bourse)", "Inscriptions et pré-inscriptions, demandes de bourse, impression des reçus."),
      "en": ("Online registrations (bac, university, exams, grants)", "Registrations and pre-registrations, grant applications, receipt printing."),
      "ar": ("التسجيلات عبر الإنترنت (الباكالوريا، الجامعة، المباريات، المنحة)", "التسجيل والتسجيل القبلي وطلبات المنحة وطباعة الوصولات.")}, True),
    ("admin", "download", "20 Dhs", "20 Dhs", "20 درهم",
     {"fr": ("Attestations CNSS & fiscales", "Téléchargement et impression de vos attestations depuis les portails officiels."),
      "en": ("Social security & tax certificates", "Downloading and printing your certificates from the official portals."),
      "ar": ("شهادات الضمان الاجتماعي والضرائب", "تحميل وطباعة شهاداتك من البوابات الرسمية.")}, False),
    ("admin", "clipboard", "20 Dhs", "20 Dhs", "20 درهم",
     {"fr": ("Formulaires & demandes administratives", "Remplissage de formulaires en ligne ou papier, en français ou en arabe."),
      "en": ("Forms & administrative requests", "Filling in online or paper forms, in French or Arabic."),
      "ar": ("ملء الاستمارات والطلبات الإدارية", "ملء الاستمارات الرقمية أو الورقية بالعربية أو الفرنسية.")}, False),

    ("redaction", "cv", "50 Dhs", "50 Dhs", "50 درهم",
     {"fr": ("CV professionnel", "CV moderne et clair, en français, en arabe ou en anglais, livré en PDF et Word."),
      "en": ("Professional CV", "Modern, clear CV in French, Arabic or English, delivered as PDF and Word."),
      "ar": ("سيرة ذاتية احترافية", "سيرة ذاتية عصرية وواضحة بالعربية أو الفرنسية أو الإنجليزية، بصيغتي PDF وWord.")}, True),
    ("redaction", "mail", "40 Dhs", "40 Dhs", "40 درهم",
     {"fr": ("Lettre de motivation", "Lettre personnalisée pour un emploi, un stage ou une école."),
      "en": ("Cover letter", "Personalised letter for a job, an internship or a school."),
      "ar": ("رسالة تحفيز", "رسالة مخصصة لوظيفة أو تدريب أو مدرسة.")}, False),
    ("redaction", "doc", "30 Dhs", "30 Dhs", "30 درهم",
     {"fr": ("Demandes & lettres administratives", "Demande d'emploi, réclamation, attestation sur l'honneur, procuration…"),
      "en": ("Requests & formal letters", "Job requests, complaints, sworn statements, powers of attorney…"),
      "ar": ("الطلبات والرسائل الإدارية", "طلب عمل، شكاية، تصريح بالشرف، وكالة…")}, False),
    ("redaction", "keyboard", "10 Dhs / page", "10 Dhs / page", "10 دراهم / صفحة",
     {"fr": ("Saisie de documents", "Saisie de textes manuscrits ou scannés, en français et en arabe."),
      "en": ("Document typing", "Typing of handwritten or scanned texts, in French and Arabic."),
      "ar": ("رقن الوثائق", "رقن النصوص المكتوبة باليد أو الممسوحة، بالعربية والفرنسية.")}, False),
    ("redaction", "book", "à partir de 100 Dhs", "from 100 Dhs", "ابتداءً من 100 درهم",
     {"fr": ("Mise en page de rapports, mémoires & PFE", "Sommaire automatique, numérotation, normes de présentation et impression reliée."),
      "en": ("Layout of reports, theses & final projects", "Automatic table of contents, numbering, formatting standards and bound printing."),
      "ar": ("تنسيق التقارير والمذكرات ومشاريع التخرج", "فهرس تلقائي، ترقيم، معايير التقديم وطباعة مجلدة.")}, True),
    ("redaction", "globe", "50 Dhs / page", "50 Dhs / page", "50 درهم / صفحة",
     {"fr": ("Traduction FR · AR · EN", "Traduction de documents courants (non assermentée)."),
      "en": ("Translation FR · AR · EN", "Translation of everyday documents (not sworn)."),
      "ar": ("ترجمة عربية · فرنسية · إنجليزية", "ترجمة الوثائق العادية (غير محلفة).")}, False),

    ("print", "copy", "0,50 Dhs / page", "0.50 Dhs / page", "0.50 درهم / صفحة",
     {"fr": ("Photocopie noir & blanc", "A4 et A3, recto ou recto-verso."),
      "en": ("Black & white photocopy", "A4 and A3, single or double-sided."),
      "ar": ("نسخ بالأبيض والأسود", "A4 وA3، وجه واحد أو وجهان.")}, False),
    ("print", "printer", "2 Dhs / page", "2 Dhs / page", "2 درهم / صفحة",
     {"fr": ("Impression couleur", "Impression laser couleur de vos documents, envoyez-les sur WhatsApp."),
      "en": ("Colour printing", "Colour laser printing of your documents — send them on WhatsApp."),
      "ar": ("طباعة بالألوان", "طباعة ليزر بالألوان لوثائقك، أرسلها عبر واتساب.")}, True),
    ("print", "scan", "2 Dhs / page", "2 Dhs / page", "2 درهم / صفحة",
     {"fr": ("Scan & envoi par e-mail", "Numérisation PDF haute qualité et envoi immédiat."),
      "en": ("Scan & e-mail", "High-quality PDF scanning and immediate sending."),
      "ar": ("المسح الضوئي والإرسال بالبريد", "مسح بصيغة PDF عالية الجودة وإرسال فوري.")}, False),
    ("print", "camera", "25 Dhs", "25 Dhs", "25 درهم",
     {"fr": ("Photos d'identité", "Planche de photos aux normes pour vos dossiers."),
      "en": ("ID photos", "Sheet of standard-compliant photos for your files."),
      "ar": ("صور التعريف", "صور مطابقة للمعايير لملفاتك.")}, False),
    ("print", "layers", "5 Dhs", "5 Dhs", "5 دراهم",
     {"fr": ("Plastification A4", "Protégez diplômes, attestations et affiches."),
      "en": ("A4 laminating", "Protect diplomas, certificates and posters."),
      "ar": ("تغليف حراري A4", "احمِ شواهدك ووثائقك وملصقاتك.")}, False),
    ("print", "bind", "15 Dhs", "15 Dhs", "15 درهم",
     {"fr": ("Reliure spirale", "Couverture transparente et dos carton, jusqu'à 200 pages."),
      "en": ("Spiral binding", "Clear cover and card back, up to 200 pages."),
      "ar": ("تجليد حلزوني", "غلاف شفاف وظهر كرتوني حتى 200 صفحة.")}, False),

    ("digital", "card", "150 Dhs / 100 ex.", "150 Dhs / 100 pcs", "150 درهم / 100 نسخة",
     {"fr": ("Cartes de visite", "Création graphique et impression sur papier épais."),
      "en": ("Business cards", "Design and printing on thick card."),
      "ar": ("بطاقات الزيارة", "تصميم وطباعة على ورق سميك.")}, False),
    ("digital", "image", "à partir de 100 Dhs", "from 100 Dhs", "ابتداءً من 100 درهم",
     {"fr": ("Affiches & flyers", "Conception de vos supports pour un événement, un commerce ou une école."),
      "en": ("Posters & flyers", "Design for an event, a shop or a school."),
      "ar": ("الملصقات والمطويات", "تصميم مطبوعاتك لحدث أو محل تجاري أو مدرسة.")}, False),
    ("digital", "at", "20 Dhs", "20 Dhs", "20 درهم",
     {"fr": ("Création d'e-mail & comptes en ligne", "Adresse e-mail, comptes sur les plateformes administratives, mots de passe sécurisés."),
      "en": ("E-mail & online account setup", "E-mail address, accounts on administrative platforms, secure passwords."),
      "ar": ("إنشاء البريد الإلكتروني والحسابات", "بريد إلكتروني، حسابات على المنصات الإدارية وكلمات مرور آمنة.")}, False),
    ("digital", "send", "5 Dhs", "5 Dhs", "5 دراهم",
     {"fr": ("Envoi de documents par e-mail", "Nous envoyons vos dossiers et candidatures à votre place."),
      "en": ("Sending documents by e-mail", "We send your files and applications for you."),
      "ar": ("إرسال الوثائق بالبريد الإلكتروني", "نرسل ملفاتك وترشيحاتك نيابة عنك.")}, False),
]

UI = {
 "fr": dict(
    lang_name="Français", brand="Data Librairie digitale", tagline="Papeterie · Livres · Services",
    topbar="Livraison partout au Maroc · Paiement à la livraison",
    search_ph="Rechercher : stylo, cahier, CV, impression…", all="Toutes", search="Rechercher",
    order="Commander", order_wa="Commander sur WhatsApp", buy="Acheter", in_stock="En stock",
    home="Accueil", shop="Boutique", services="Services", contact="Contact", about="À propos",
    delivery="Livraison et retours", terms="Conditions générales de vente", all_cats="Toutes les catégories", cats="Catégories",
    see_all="Voir tout", all_shop="Toute la boutique", nos_rayons="Nos rayons", nos_rayons_sub="Tout pour l’école, le bureau et la création",
    new="Nouveautés", new_sub="Les derniers produits arrivés en magasin", fav="Coups de cœur", fav_sub="La sélection de nos libraires",
    promo="Promotions", promo_sub="Profitez de nos meilleures offres", products="produits",
    hero_kicker="Papeterie · Livres · Services", hero_title="Data Librairie digitale",
    hero_text="Fournitures, livres et services administratifs en ligne : tout au même endroit.",
    hero_btn="Découvrir la boutique",
    hero2_title="Vos démarches, sans vous déplacer", hero2_text="CV, certificat négatif, auto-entrepreneur, inscriptions… on s’en occupe.", hero2_btn="Voir les services",
    hero3_title="Envoyez-nous votre liste scolaire", hero3_text="Une photo de la liste sur WhatsApp : nous préparons le colis.", hero3_btn="Envoyer ma liste",
    promo1_t="Services administratifs", promo1_s="CV, RC, auto-entrepreneur…", promo1_b="Voir les services",
    promo2_t="Liste scolaire", promo2_s="On prépare votre colis complet", promo2_b="Envoyer ma liste",
    f1="Livraison rapide", f1s="Partout au Maroc", f2="Paiement à la livraison", f2s="Payez en recevant",
    f3="Services en ligne", f3s="Démarches & rédaction", f4="Qualité garantie", f4s="Grandes marques",
    svc_title="Nos services digitaux", svc_sub="Démarches administratives, rédaction, impression, marketing digital et création web : on s’occupe de tout.",
    svc_ask="Demander ce service", svc_how="Comment ça marche ?",
    svc_steps=["Écrivez-nous sur WhatsApp avec le service souhaité.", "Envoyez les documents demandés en photo ou en PDF.", "Nous traitons votre demande et vous livrons le résultat."],
    svc_note="Tarifs sur demande : contactez-nous sur WhatsApp pour un devis gratuit. Les frais officiels de l’administration, s’il y en a, sont payés au tarif réel.",
    list_t="Envoyez-nous votre liste de fournitures", list_s="Prenez la liste de l’école en photo, envoyez-la sur WhatsApp : nous préparons le colis et vous livrons.", list_b="Envoyer sur WhatsApp",
    footer_about="Votre librairie-papeterie digitale : fournitures scolaires et de bureau, livres, beaux-arts et services administratifs en ligne.",
    rights="Tous droits réservés", info="Informations", phone="Téléphone", hours="Horaires", hours_v="Lundi – Samedi : 9h00 – 22h00", address_l="Adresse", address_v="514 Charaf, Mag 2, Marrakech", map="Voir sur la carte", plan_t="Plan d’accès", plan_s="Itinéraire depuis Marjane, route de Casablanca, jusqu’à la librairie.", plan_b="Itinéraire depuis Marjane route de Casa", plan_o="Ouvrir dans Google Maps", plan_from="Départ : Marjane, route de Casablanca", plan_to="Arrivée : 514 Charaf, Mag 2", write_wa="Écrire sur WhatsApp",
    pay1="Paiement à la livraison", pay2="Livraison partout au Maroc",
    results_for="Résultats pour", no_result="Aucun résultat. Essayez un autre mot, ou demandez-nous sur WhatsApp.", all_products="Tous les produits",
    ref="Réf.", category="Catégorie", qty="Quantité", similar="Produits similaires", desc="Description",
    wa_hello="Bonjour, je souhaite commander :", wa_name="Mon nom :", wa_addr="Mon adresse de livraison :", wa_unit="l’unité",
    wa_service="Bonjour, je souhaite le service :", wa_list="Bonjour, je souhaite envoyer ma liste de fournitures scolaires.", wa_q="Bonjour, j’ai une question.",
    toast="Pour commander, utilisez WhatsApp : nous confirmons rapidement.",
    notfound="Page introuvable", notfound_t="Cette page n’existe pas ou a été déplacée.", back="Retour à l’accueil",
    page_x="Page", of="sur", sale="Promo", menu="Menu", close="Fermer", prev="Précédent", next="Suivant",
 ),
 "en": dict(
    lang_name="English", brand="Data Digital Bookshop", tagline="Stationery · Books · Services",
    topbar="Delivery all over Morocco · Cash on delivery",
    search_ph="Search: pen, notebook, CV, printing…", all="All", search="Search",
    order="Order", order_wa="Order on WhatsApp", buy="Buy", in_stock="In stock",
    home="Home", shop="Shop", services="Services", contact="Contact", about="About us",
    delivery="Delivery & returns", terms="Terms of sale", all_cats="All categories", cats="Categories",
    see_all="See all", all_shop="Whole shop", nos_rayons="Our departments", nos_rayons_sub="Everything for school, office and creativity",
    new="New arrivals", new_sub="The latest products in store", fav="Staff picks", fav_sub="Our booksellers’ selection",
    promo="Special offers", promo_sub="Make the most of our best deals", products="products",
    hero_kicker="Stationery · Books · Services", hero_title="Data Digital Bookshop",
    hero_text="Supplies, books and online administrative services: everything in one place.",
    hero_btn="Explore the shop",
    hero2_title="Your paperwork, without leaving home", hero2_text="CVs, negative certificate, self-employed status, registrations… we take care of it.", hero2_btn="See our services",
    hero3_title="Send us your school list", hero3_text="A photo of the list on WhatsApp: we prepare your parcel.", hero3_btn="Send my list",
    promo1_t="Administrative services", promo1_s="CV, trade register, self-employed…", promo1_b="See services",
    promo2_t="School list", promo2_s="We prepare your complete parcel", promo2_b="Send my list",
    f1="Fast delivery", f1s="All over Morocco", f2="Cash on delivery", f2s="Pay when you receive",
    f3="Online services", f3s="Paperwork & writing", f4="Quality guaranteed", f4s="Top brands",
    svc_title="Our digital services", svc_sub="Administrative procedures, writing, printing, digital marketing and web creation: we handle it all.",
    svc_ask="Request this service", svc_how="How does it work?",
    svc_steps=["Message us on WhatsApp with the service you need.", "Send the required documents as photos or PDF.", "We process your request and deliver the result."],
    svc_note="Prices on request: contact us on WhatsApp for a free quote. Official administration fees, if any, are charged at cost.",
    list_t="Send us your school supplies list", list_s="Take a photo of the school list and send it on WhatsApp: we prepare and deliver your parcel.", list_b="Send on WhatsApp",
    footer_about="Your digital bookshop & stationer: school and office supplies, books, fine arts and online administrative services.",
    rights="All rights reserved", info="Information", phone="Phone", hours="Opening hours", hours_v="Monday – Saturday: 9:00 am – 10:00 pm", address_l="Address", address_v="514 Charaf, Shop 2, Marrakech", map="View on map", plan_t="How to find us", plan_s="Directions from Marjane, Casablanca road, to the bookshop.", plan_b="Directions from Marjane (Casablanca road)", plan_o="Open in Google Maps", plan_from="From: Marjane, Casablanca road", plan_to="To: 514 Charaf, Shop 2", write_wa="Message us on WhatsApp",
    pay1="Cash on delivery", pay2="Delivery all over Morocco",
    results_for="Results for", no_result="No results. Try another word, or ask us on WhatsApp.", all_products="All products",
    ref="SKU", category="Category", qty="Quantity", similar="Related products", desc="Description",
    wa_hello="Hello, I would like to order:", wa_name="My name:", wa_addr="My delivery address:", wa_unit="each",
    wa_service="Hello, I would like the service:", wa_list="Hello, I would like to send my school supplies list.", wa_q="Hello, I have a question.",
    toast="To order, please use WhatsApp: we confirm quickly.",
    notfound="Page not found", notfound_t="This page does not exist or has moved.", back="Back to home",
    page_x="Page", of="of", sale="Sale", menu="Menu", close="Close", prev="Previous", next="Next",
 ),
 "ar": dict(
    lang_name="العربية", brand="Data المكتبة الرقمية", tagline="أدوات مكتبية · كتب · خدمات",
    topbar="التوصيل إلى جميع مدن المغرب · الدفع عند الاستلام",
    search_ph="ابحث: قلم، دفتر، سيرة ذاتية، طباعة…", all="الكل", search="بحث",
    order="اطلب", order_wa="اطلب عبر واتساب", buy="اشترِ", in_stock="متوفر",
    home="الرئيسية", shop="المتجر", services="الخدمات", contact="اتصل بنا", about="من نحن",
    delivery="التوصيل والإرجاع", terms="الشروط العامة للبيع", all_cats="جميع الأقسام", cats="الأقسام",
    see_all="عرض الكل", all_shop="كل المتجر", nos_rayons="أقسامنا", nos_rayons_sub="كل ما تحتاجه للمدرسة والمكتب والإبداع",
    new="وصل حديثاً", new_sub="أحدث المنتجات في المتجر", fav="اختياراتنا", fav_sub="مختارات الكتبيين",
    promo="التخفيضات", promo_sub="استفد من أفضل عروضنا", products="منتج",
    hero_kicker="أدوات مكتبية · كتب · خدمات", hero_title="Data المكتبة الرقمية",
    hero_text="اللوازم والكتب والخدمات الإدارية عبر الإنترنت: كل شيء في مكان واحد.",
    hero_btn="اكتشف المتجر",
    hero2_title="إجراءاتك الإدارية دون عناء التنقل", hero2_text="السيرة الذاتية، الشهادة السلبية، المقاول الذاتي، التسجيلات… نتكفل بها.", hero2_btn="اكتشف الخدمات",
    hero3_title="أرسل لنا لائحة الأدوات المدرسية", hero3_text="صورة للائحة عبر واتساب ونحضر لك الطلبية.", hero3_btn="أرسل لائحتي",
    promo1_t="الخدمات الإدارية", promo1_s="سيرة ذاتية، سجل تجاري، مقاول ذاتي…", promo1_b="اكتشف الخدمات",
    promo2_t="اللائحة المدرسية", promo2_s="نحضر لك الطلبية كاملة", promo2_b="أرسل لائحتي",
    f1="توصيل سريع", f1s="إلى جميع أنحاء المغرب", f2="الدفع عند الاستلام", f2s="ادفع عند التوصل", f3="خدمات رقمية", f3s="إجراءات وتحرير", f4="جودة مضمونة", f4s="علامات معروفة",
    svc_title="خدماتنا الرقمية", svc_sub="الإجراءات الإدارية، التحرير، الطباعة، التسويق الرقمي وإنشاء المواقع: نتكفل بكل شيء.",
    svc_ask="اطلب هذه الخدمة", svc_how="كيف تتم العملية؟",
    svc_steps=["راسلنا عبر واتساب بالخدمة التي تحتاجها.", "أرسل الوثائق المطلوبة كصور أو بصيغة PDF.", "نعالج طلبك ونسلمك النتيجة."],
    svc_note="الأسعار عند الطلب: راسلونا عبر واتساب للحصول على عرض مجاني. الرسوم الرسمية للإدارة، إن وجدت، تُؤدّى حسب التعريفة الحقيقية.",
    list_t="أرسل لنا لائحة الأدوات المدرسية", list_s="التقط صورة للائحة وأرسلها عبر واتساب: نحضر الطلبية ونوصلها إليك.", list_b="أرسل عبر واتساب",
    footer_about="مكتبتك الرقمية: لوازم مدرسية ومكتبية، كتب، فنون وخدمات إدارية عبر الإنترنت.",
    rights="جميع الحقوق محفوظة", info="معلومات", phone="الهاتف", hours="أوقات العمل", hours_v="من الإثنين إلى السبت، من 9:00 صباحاً إلى 22:00 ليلاً", address_l="العنوان", address_v="514 الشرف، المحل 2، مراكش", map="عرض على الخريطة", plan_t="خريطة الوصول", plan_s="الطريق من مرجان طريق الدار البيضاء إلى المكتبة.", plan_b="الطريق من مرجان طريق الدار البيضاء", plan_o="فتح في خرائط Google", plan_from="الانطلاق: مرجان، طريق الدار البيضاء", plan_to="الوصول: 514 الشرف، المحل 2", write_wa="راسلنا عبر واتساب",
    pay1="الدفع عند الاستلام", pay2="التوصيل لجميع المدن",
    results_for="نتائج البحث عن", no_result="لا توجد نتائج. جرّب كلمة أخرى أو اسألنا عبر واتساب.", all_products="جميع المنتجات",
    ref="المرجع", category="القسم", qty="الكمية", similar="منتجات مشابهة", desc="الوصف",
    wa_hello="السلام عليكم، أريد طلب:", wa_name="الاسم:", wa_addr="عنوان التوصيل:", wa_unit="للوحدة",
    wa_service="السلام عليكم، أريد خدمة:", wa_list="السلام عليكم، أريد إرسال لائحة الأدوات المدرسية.", wa_q="السلام عليكم، لدي سؤال.",
    toast="للطلب، استعمل واتساب وسنؤكد طلبك بسرعة.",
    notfound="الصفحة غير موجودة", notfound_t="هذه الصفحة غير موجودة أو تم نقلها.", back="العودة إلى الرئيسية",
    page_x="صفحة", of="من", sale="تخفيض", menu="القائمة", close="إغلاق", prev="السابق", next="التالي",
 ),
}

# Pages de contenu (HTML simple) par langue
PAGES = {
 "a-propos": {
  "fr": ("À propos", "<p>Bienvenue à la <strong>Data Librairie digitale</strong> ! Nous accompagnons les élèves, les parents, les écoles et les entreprises avec un large choix de fournitures scolaires et de bureau, de livres et de matériel de beaux-arts.</p><p>Nous sommes aussi votre <strong>espace de services digitaux</strong> : démarches administratives en ligne, rédaction de CV et de lettres, impression, scan et mise en page de vos documents.</p><h2>Nos engagements</h2><ul><li>Des marques de qualité au meilleur prix</li><li>Les listes scolaires préparées pour vous</li><li>Livraison partout au Maroc, paiement à la livraison</li><li>Un conseil personnalisé en magasin et sur WhatsApp</li></ul>"),
  "en": ("About us", "<p>Welcome to the <strong>Data Digital Bookshop</strong>! We support pupils, parents, schools and companies with a wide range of school and office supplies, books and fine-arts materials.</p><p>We are also your <strong>digital services point</strong>: online administrative procedures, CV and letter writing, printing, scanning and document layout.</p><h2>Our commitments</h2><ul><li>Quality brands at the best price</li><li>School lists prepared for you</li><li>Delivery all over Morocco, cash on delivery</li><li>Personal advice in store and on WhatsApp</li></ul>"),
  "ar": ("من نحن", "<p>مرحباً بكم في <strong>Data المكتبة الرقمية</strong>! نرافق التلاميذ والآباء والمدارس والمقاولات بتشكيلة واسعة من اللوازم المدرسية والمكتبية والكتب وأدوات الفنون.</p><p>نحن أيضاً <strong>فضاؤكم للخدمات الرقمية</strong>: الإجراءات الإدارية عبر الإنترنت، تحرير السير الذاتية والرسائل، الطباعة والمسح الضوئي وتنسيق الوثائق.</p><h2>التزاماتنا</h2><ul><li>علامات ذات جودة بأفضل الأسعار</li><li>تحضير اللوائح المدرسية</li><li>التوصيل إلى جميع أنحاء المغرب والدفع عند الاستلام</li><li>نصيحة شخصية في المتجر وعبر واتساب</li></ul>"),
 },
 "livraison-retours": {
  "fr": ("Livraison et retours", "<h2>Livraison</h2><ul><li>Livraison partout au Maroc en 24 à 72 h selon la ville.</li><li>Frais de livraison : 30 Dhs. Livraison gratuite dès 300 Dhs d’achat.</li><li>Retrait gratuit en magasin.</li></ul><h2>Paiement</h2><p>Vous payez en espèces à la réception de votre commande.</p><h2>Retours</h2><p>Un article ne vous convient pas ? Vous disposez de 7 jours après réception pour nous le retourner, dans son emballage d’origine et non utilisé. Contactez-nous avant tout retour.</p>"),
  "en": ("Delivery & returns", "<h2>Delivery</h2><ul><li>Delivery all over Morocco within 24 to 72 hours depending on the city.</li><li>Delivery fee: 30 Dhs. Free delivery from 300 Dhs.</li><li>Free in-store pickup.</li></ul><h2>Payment</h2><p>You pay in cash when you receive your order.</p><h2>Returns</h2><p>Not happy with an item? You have 7 days after delivery to return it, unused and in its original packaging. Please contact us first.</p>"),
  "ar": ("التوصيل والإرجاع", "<h2>التوصيل</h2><ul><li>التوصيل إلى جميع مدن المغرب خلال 24 إلى 72 ساعة حسب المدينة.</li><li>مصاريف التوصيل: 30 درهماً. التوصيل مجاني ابتداءً من 300 درهم.</li><li>الاستلام مجاني من المتجر.</li></ul><h2>الأداء</h2><p>تدفع نقداً عند استلام طلبيتك.</p><h2>الإرجاع</h2><p>لم يناسبك منتج؟ لديك 7 أيام بعد الاستلام لإرجاعه غير مستعمل وفي غلافه الأصلي. تواصل معنا قبل أي إرجاع.</p>"),
 },
 "conditions-generales-de-vente": {
  "fr": ("Conditions générales de vente", "<p><em>Modèle à compléter et à faire vérifier avant la mise en ligne.</em></p><h2>1. Objet</h2><p>Les présentes conditions régissent les ventes et prestations de services réalisées par [nom de la société], [adresse], RC [numéro], ICE [numéro].</p><h2>2. Prix</h2><p>Les prix sont indiqués en dirhams marocains (MAD), toutes taxes comprises, hors frais de livraison. Les frais officiels des administrations ne sont pas inclus dans les prix des services.</p><h2>3. Commande</h2><p>Le client ajoute les produits à son panier puis remplit le bon de commande (coordonnées, mode de livraison, mode de paiement). La validation du bon de commande vaut acceptation des présentes conditions. La commande est ensuite confirmée par WhatsApp ou par téléphone, avec les frais de livraison. En cas d’erreur, le client peut demander l’annulation dans les 24 h. En cas d’indisponibilité d’un produit, le client en est informé et peut annuler ou modifier sa commande.</p><h2>4. Paiement</h2><p>Pour régler sa commande, le client choisit le moyen de paiement parmi ceux proposés sur le bon de commande : paiement à la livraison (espèces), virement bancaire, paiement en magasin lors du retrait et, lorsqu’il est activé, paiement par carte bancaire. Les paiements par carte sont sécurisés par le Centre Monétique Interbancaire (CMI) ; les données bancaires ne sont jamais transmises à la librairie. En cas de virement, la commande est préparée dès réception des fonds.</p><h2>5. Livraison</h2><p>Les produits sont livrés à l’adresse indiquée sur le bon de commande, partout au Maroc, ou retirés gratuitement en magasin. Les frais de livraison dépendent de la ville et sont communiqués avant l’envoi. Le client vérifie la marchandise à la réception et signale tout dommage dans un délai d’un jour.</p><h2>6. Services administratifs</h2><p>Nous agissons comme intermédiaire et ne pouvons garantir la décision de l’administration. Les documents transmis sont utilisés uniquement pour la démarche demandée.</p>"),
  "en": ("Terms of sale", "<p><em>Template to complete and have checked before publishing.</em></p><h2>1. Purpose</h2><p>These terms govern the sales and services provided by [company name], [address], RC [number], ICE [number].</p><h2>2. Prices</h2><p>Prices are in Moroccan dirhams (MAD), all taxes included, excluding delivery. Official administration fees are not included in service prices.</p><h2>3. Orders</h2><p>The customer adds products to the cart and fills in the order form (details, delivery method, payment method). Submitting the order form means accepting these terms. The order is then confirmed on WhatsApp or by phone, together with the delivery fee. In case of a mistake, the customer may request cancellation within 24 hours. If a product is unavailable, the customer is informed and may cancel or change the order.</p><h2>4. Payment</h2><p>The customer chooses a payment method from those offered on the order form: cash on delivery, bank transfer, payment in store at pickup and, when enabled, bank card. Card payments are secured by the Centre Monétique Interbancaire (CMI); card details are never shared with the shop. For bank transfers, the order is prepared once the funds are received.</p><h2>5. Delivery</h2><p>Products are delivered to the address given on the order form, anywhere in Morocco, or picked up free of charge in store. Delivery fees depend on the city and are communicated before shipping. The customer checks the goods on receipt and reports any damage within one day.</p><h2>6. Administrative services</h2><p>We act as an intermediary and cannot guarantee the administration’s decision. Documents you send are used only for the requested procedure.</p>"),
  "ar": ("الشروط العامة للبيع", "<p><em>نموذج يجب إتمامه والتحقق منه قبل النشر.</em></p><h2>1. الموضوع</h2><p>تنظم هذه الشروط عمليات البيع والخدمات التي تقدمها [اسم الشركة]، [العنوان]، السجل التجاري [رقم]، ICE [رقم].</p><h2>2. الأسعار</h2><p>الأسعار بالدرهم المغربي شاملة للضرائب وبدون مصاريف التوصيل. الرسوم الرسمية للإدارات غير مشمولة في أسعار الخدمات.</p><h2>3. الطلب</h2><p>يضيف الزبون المنتجات إلى السلة ثم يملأ ورقة الطلب (المعلومات، طريقة التوصيل، طريقة الأداء). يُعدّ تأكيد ورقة الطلب قبولاً لهذه الشروط. يتم بعد ذلك تأكيد الطلب عبر واتساب أو الهاتف مع مصاريف التوصيل. في حالة الخطأ، يمكن للزبون طلب الإلغاء خلال 24 ساعة. وفي حالة عدم توفر منتج، يتم إخباره ويمكنه إلغاء الطلب أو تعديله.</p><h2>4. الأداء</h2><p>يختار الزبون طريقة الأداء من بين الطرق المقترحة في ورقة الطلب: الدفع عند الاستلام نقداً، التحويل البنكي، الأداء في المتجر عند الاستلام، وعند تفعيله الأداء بالبطاقة البنكية. عمليات الأداء بالبطاقة مؤمَّنة من طرف المركز النقدي البيبنكي (CMI)، ولا تُرسل معلومات البطاقة إلى المكتبة أبداً. في حالة التحويل، يُجهَّز الطلب فور التوصل بالمبلغ.</p><h2>5. التوصيل</h2><p>تُسلَّم المنتجات إلى العنوان المذكور في ورقة الطلب في جميع أنحاء المغرب، أو تُستلم مجاناً من المتجر. تختلف مصاريف التوصيل حسب المدينة ويتم إبلاغ الزبون بها قبل الإرسال. يتحقق الزبون من السلعة عند الاستلام ويبلغ عن أي ضرر داخل أجل يوم واحد.</p><h2>6. الخدمات الإدارية</h2><p>نعمل كوسيط ولا يمكننا ضمان قرار الإدارة. تُستعمل الوثائق المرسلة فقط للإجراء المطلوب.</p>"),
 },
}

# --- Marketing digital & création web (voir web_services.py) ---
import web_services as _W
SERVICE_GROUPS.append(_W.GROUP)
SERVICES.extend(_W.SERVICES)

# --- Politique de confidentialité (exigée par Google Play) ---
PAGES["politique-de-confidentialite"] = {
 "fr": ("Politique de confidentialité", "<p>Dernière mise à jour : 1er décembre 2026.</p>"
  "<p>Cette politique s’applique au site datalibrairie.com et à l’application mobile <strong>Data Librairie</strong> (Android), édités par Data Librairie digitale, 514 Charaf, Mag 2, Marrakech, Maroc.</p>"
  "<h2>1. Données que nous recevons</h2><ul><li><strong>Votre commande</strong> : quand vous validez une commande, le site prépare un message WhatsApp contenant votre nom, votre téléphone, votre adresse de livraison et les articles choisis. Ces informations nous parviennent seulement si vous envoyez ce message.</li>"
  "<li><strong>Vos messages</strong> : ce que vous nous écrivez sur WhatsApp, par téléphone ou par e-mail.</li></ul>"
  "<p>Nous ne créons pas de compte client, nous n’utilisons ni publicité ciblée ni outil de mesure d’audience, et nous ne demandons pas l’accès à votre position, à vos contacts, à votre appareil photo ou à vos fichiers.</p>"
  "<h2>2. Données stockées sur votre téléphone</h2><p>Votre panier et vos préférences (langue, mode nuit) sont enregistrés uniquement sur votre appareil. Une copie des pages visitées est gardée sur votre appareil pour que l’application fonctionne plus vite et hors connexion. Vous pouvez tout effacer en vidant les données de l’application ou du navigateur.</p>"
  "<h2>3. Utilisation</h2><p>Vos informations servent uniquement à préparer, livrer et suivre votre commande ou votre demande de service, et à vous répondre. Elles ne sont jamais vendues.</p>"
  "<h2>4. Services de tiers</h2><p>Les commandes passent par WhatsApp (Meta) et la carte par Google Maps (Google) : leurs propres politiques de confidentialité s’appliquent lorsque vous les utilisez. Le site est hébergé par GitHub Pages.</p>"
  "<h2>5. Conservation et vos droits</h2><p>Nous gardons les informations de commande le temps nécessaire au suivi de la commande et aux obligations légales. Conformément à la loi marocaine 09-08, vous pouvez demander l’accès, la rectification ou la suppression de vos données en nous écrivant sur WhatsApp au +212 760-923785.</p>"
  "<h2>6. Enfants</h2><p>Les commandes doivent être passées par un adulte (parent ou tuteur).</p>"),
 "en": ("Privacy policy", "<p>Last updated: 1 December 2026.</p>"
  "<p>This policy covers datalibrairie.com and the <strong>Data Librairie</strong> Android app, published by Data Librairie digitale, 514 Charaf, Shop 2, Marrakech, Morocco.</p>"
  "<h2>1. Data we receive</h2><ul><li><strong>Your order</strong>: when you place an order, the site prepares a WhatsApp message with your name, phone number, delivery address and chosen items. We only receive it if you send that message.</li>"
  "<li><strong>Your messages</strong>: what you send us by WhatsApp, phone or e-mail.</li></ul>"
  "<p>We do not create customer accounts, use targeted advertising or audience-measurement tools, or ask for access to your location, contacts, camera or files.</p>"
  "<h2>2. Data stored on your phone</h2><p>Your cart and preferences (language, dark mode) are saved only on your device, along with a copy of visited pages so the app is faster and works offline. Clearing the app or browser data removes everything.</p>"
  "<h2>3. Use</h2><p>Your information is used only to prepare, deliver and follow up your order or service request and to reply to you. It is never sold.</p>"
  "<h2>4. Third-party services</h2><p>Orders go through WhatsApp (Meta) and the map through Google Maps (Google); their own privacy policies apply when you use them. The site is hosted on GitHub Pages.</p>"
  "<h2>5. Retention and your rights</h2><p>We keep order information as long as needed to follow up the order and meet legal obligations. Under Moroccan law 09-08 you may request access, correction or deletion by messaging us on WhatsApp at +212 760-923785.</p>"
  "<h2>6. Children</h2><p>Orders must be placed by an adult (parent or guardian).</p>"),
 "ar": ("سياسة الخصوصية", "<p>آخر تحديث: 1 دجنبر 2026.</p>"
  "<p>تسري هذه السياسة على الموقع datalibrairie.com وعلى تطبيق <strong>Data Librairie</strong> لأندرويد، الصادرين عن Data المكتبة الرقمية، 514 الشرف، المحل 2، مراكش، المغرب.</p>"
  "<h2>1. المعطيات التي نتلقاها</h2><ul><li><strong>طلبك</strong>: عند تأكيد الطلب، يُعِدّ الموقع رسالة واتساب تتضمن اسمك ورقم هاتفك وعنوان التوصيل والمنتجات المختارة، ولا نتوصل بها إلا إذا أرسلت هذه الرسالة.</li>"
  "<li><strong>رسائلك</strong>: ما تكتبه لنا عبر واتساب أو الهاتف أو البريد الإلكتروني.</li></ul>"
  "<p>لا ننشئ حسابات للزبناء، ولا نستعمل الإعلانات الموجهة أو أدوات قياس الزيارات، ولا نطلب الوصول إلى موقعك أو جهات اتصالك أو الكاميرا أو ملفاتك.</p>"
  "<h2>2. المعطيات المحفوظة على هاتفك</h2><p>تُحفظ سلتك وتفضيلاتك (اللغة، الوضع الليلي) على جهازك فقط، مع نسخة من الصفحات التي زرتها ليعمل التطبيق بسرعة ودون اتصال. يمكنك حذف كل شيء بمسح بيانات التطبيق أو المتصفح.</p>"
  "<h2>3. الاستعمال</h2><p>تُستعمل معلوماتك فقط لإعداد طلبك أو خدمتك وتوصيلها وتتبعها والرد عليك، ولا تُباع أبداً.</p>"
  "<h2>4. خدمات أطراف أخرى</h2><p>تمر الطلبات عبر واتساب (Meta) والخريطة عبر خرائط Google (Google)، وتسري سياسات الخصوصية الخاصة بهما عند استعمالهما. الموقع مستضاف على GitHub Pages.</p>"
  "<h2>5. مدة الحفظ وحقوقك</h2><p>نحتفظ بمعلومات الطلب المدة اللازمة لتتبعه وللالتزامات القانونية. وفقاً للقانون المغربي 09-08 يمكنك طلب الاطلاع على معطياتك أو تصحيحها أو حذفها بمراسلتنا عبر واتساب على الرقم ‎+212 760-923785.</p>"
  "<h2>6. الأطفال</h2><p>يجب أن يتم الطلب من طرف شخص راشد (الأب أو الأم أو الولي).</p>"),
}
UI["fr"]["privacy"] = "Confidentialité"; UI["en"]["privacy"] = "Privacy"; UI["ar"]["privacy"] = "الخصوصية"
