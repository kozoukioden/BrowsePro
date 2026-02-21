import webbrowser

def display_menu(options, title):
    print(f"\n{title}")
    for index, option in enumerate(options, start=1):
        print(f"{index}. {option}")
    choice = input("Bir seçim yapın (Çıkmak için 0'a basın): ")
    return int(choice) - 1

def display_sites(bookmarks, category):
    sites = bookmarks[category]
    print(f"\n{category} siteleri:")
    for index, (site, info) in enumerate(sites.items(), start=1):
        print(f"{index}. {site} - {info['description']}")
    choice = input("Bir site seçin (Çıkmak için 0'a basın): ")
    return int(choice) - 1

def main():
    bookmarks = {
        "Arama Motorları": {
            "DuckDuckGo": {
                "url": "https://duckduckgo.com/",
                "description": "Gizliliğe önem veren, kullanıcı verilerini takip etmeyen bir arama motoru."
            },
            "Google": {
                "url": "https://www.google.com/",
                "description": "Dünyanın en yaygın kullanılan arama motoru, çeşitli hizmetlerle entegre çalışır."
            },
            "Google Görseller": {
                "url": "https://images.google.com/imghp?hl=tr&gl=tr&gws_rd=ssl",
                "description": "Görsel arama motoru, resimlere dayalı aramalar yapmanıza olanak tanır."
            },
            "Bing": {
                "url": "https://www.bing.com/",
                "description": "Microsoft'un arama motoru, görsel arama ve video aramalarıyla bilinir."
            },
            "Ecosia": {
                "url": "https://www.ecosia.org/",
                "description": "Arama yaparak çevreyi korumaya yardımcı olan, kârını ağaç dikmeye yönlendiren arama motoru."
            },
            "Yahoo": {
                "url": "https://www.yahoo.com/",
                "description": "Haberler, e-posta ve çeşitli içeriklerle entegre bir arama motoru."
            },
            "Yandex": {
                "url": "https://yandex.com/",
                "description": "Rusya merkezli, haritalar ve görseller gibi ek hizmetler sunan arama motoru."
            },
            "Startpage": {
                "url": "https://www.startpage.com/",
                "description": "Gizlilik odaklı, Google arama sonuçlarını anonimleştirilmiş bir şekilde sunan arama motoru."
            },
            "Swisscows": {
                "url": "https://swisscows.com/",
                "description": "Aile dostu ve gizliliğe odaklanan, verilerinizi izlemeyen İsviçre merkezli arama motoru."
            },
            "Qwant": {
                "url": "https://www.qwant.com/",
                "description": "Gizliliğe önem veren, Avrupa merkezli bir arama motoru."
            },
            "WolframAlpha": {
                "url": "https://www.wolframalpha.com/",
                "description": "Matematiksel hesaplamalar ve bilimsel sorulara cevap veren bir arama motoru."
            },
            "Gigablast": {
                "url": "https://www.gigablast.com/",
                "description": "Açık kaynaklı bir arama motoru, gizlilik odaklı ve büyük miktarda veri sunar."
            },
            "Mojeek": {
                "url": "https://www.mojeek.com/",
                "description": "Tamamen bağımsız bir dizin kullanan, gizliliğe odaklanan bir arama motoru."
            },
            "MetaGer": {
                "url": "https://metager.org/",
                "description": "Gizlilik dostu, birden fazla kaynaktan bilgi sağlayan Alman merkezli arama motoru."
            }
        },
        "E-posta Hizmetleri": {
            "Mail.com": {
                "url": "https://www.mail.com/",
                "description": "Kullanıcıların ücretsiz e-posta adresi alabileceği, çeşitli alan adı seçenekleri sunan bir hizmet."
            },
            "Gmail": {
                "url": "https://mail.google.com/",
                "description": "Google tarafından sunulan popüler ve güçlü e-posta hizmeti."
            },
            "Yahoo Mail": {
                "url": "https://mail.yahoo.com/",
                "description": "Yahoo tarafından sunulan geniş kullanıcı kitlesine hitap eden e-posta hizmeti."
            },
            "Zoho Mail": {
                "url": "https://mail.zoho.eu/zm/#mail/folder/inbox",
                "description": "Zoho'nun reklamsız ve güvenli e-posta hizmeti, iş dünyasına yönelik çözümler sunar."
            },
            "Geçici Mail": {
                "url": "https://tempail.com/tr/",
                "description": "Anlık geçici e-posta adresi sağlayarak kısa süreli kullanımlar için e-posta hizmeti sunar."
            },
            "Yandex Mail": {
                "url": "https://mail.yandex.com/",
                "description": "Yandex'in bulut tabanlı ve kullanıcı dostu e-posta hizmeti."
            },
            "ProtonMail": {
                "url": "https://protonmail.com/",
                "description": "Gizlilik ve güvenlik odaklı, uçtan uca şifreleme sağlayan İsviçre merkezli e-posta servisi."
            },
            "Tutanota": {
                "url": "https://tutanota.com/",
                "description": "Uçtan uca şifrelenmiş, gizlilik dostu bir e-posta servisi."
            },
            "GMX Mail": {
                "url": "https://www.gmx.com/",
                "description": "Ücretsiz ve güvenilir bir e-posta hizmeti, geniş depolama alanı sunar."
            },
            "Outlook": {
                "url": "https://outlook.live.com/",
                "description": "Microsoft'un sunduğu popüler e-posta hizmeti, Office 365 ile entegre çalışır."
            },
            "Hushmail": {
                "url": "https://www.hushmail.com/",
                "description": "Güvenlik ve gizlilik odaklı, şifrelenmiş bir e-posta hizmeti."
            },
            "FastMail": {
                "url": "https://www.fastmail.com/",
                "description": "Hızlı ve güvenilir, gizlilik dostu bir e-posta hizmeti."
            },
            "Mailfence": {
                "url": "https://mailfence.com/",
                "description": "Güvenli ve şifrelenmiş e-posta hizmeti sunan, gizlilik odaklı bir servis."
            },
            "Runbox": {
                "url": "https://runbox.com/",
                "description": "Güvenlik ve gizlilik odaklı Norveç merkezli e-posta servisi, sürdürülebilir enerji kullanır."
            },
            "Posteo": {
                "url": "https://posteo.de/en",
                "description": "Çevre dostu ve güvenli, şifrelenmiş bir e-posta hizmeti."
            }
        },
        "Video ve Bulut Hizmetleri": {
            "YouTube": {
                "url": "https://www.youtube.com/",
                "description": "Video içeriklerini izleyip paylaşabileceğiniz dünyanın en büyük video platformu."
            },
            "Google Drive": {
                "url": "https://www.google.com.tr/drive/about.html",
                "description": "Dosya depolama, paylaşma ve işbirliği yapma imkanı sunan Google'ın bulut hizmeti."
            },
            "Dropbox Onboarding": {
                "url": "https://www.dropbox.com/onboarding/use-case",
                "description": "Kullanıcıların Dropbox'ı nasıl kullanabileceğine dair rehber sunan özel onboarding sayfası."
            },
            "Microsoft OneDrive": {
                "url": "https://www.microsoft.com/tr-tr/microsoft-365/onedrive/online-cloud-storage",
                "description": "Microsoft tarafından sunulan, dosyalarınızı saklamanıza ve erişmenize olanak tanıyan bulut depolama hizmeti."
            },
            "pCloud": {
                "url": "https://www.pcloud.com/tr/eu3?va-red=Nzc4OTo5NDAz",
                "description": "Güvenli bulut depolama hizmeti sunan, dosya paylaşımı ve yedekleme özellikleri ile öne çıkan platform."
            },
            "Box": {
                "url": "https://www.box.com",
                "description": "İşletmeler için tasarlanmış, güvenli içerik yönetimi ve işbirliği araçları sunan bulut depolama hizmeti."
            },
            "MediaFire": {
                "url": "https://www.mediafire.com",
                "description": "Dosya paylaşımı ve depolama için kullanıcı dostu araçlar sunan popüler bir bulut depolama servisi."
            },
            "Sync": {
                "url": "https://www.sync.com",
                "description": "Veri gizliliğine odaklanmış, güvenli bulut depolama ve dosya paylaşım hizmeti sunan platform."
            },
            "IDrive": {
                "url": "https://www.idrive.com",
                "description": "Çeşitli cihazlardan veri yedeklemek ve senkronize etmek için kullanılan kapsamlı bulut depolama hizmeti."
            },
            "Tresorit": {
                "url": "https://tresorit.com",
                "description": "Endüstri lideri şifreleme teknolojileri ile güvenliği ön planda tutan bulut depolama ve dosya paylaşım hizmeti."
            },
            "SpiderOak": {
                "url": "https://spideroak.com",
                "description": "Gizliliğe büyük önem veren, şifreleme ile korunan bulut depolama ve iletişim hizmeti."
            },
            "Vimeo": {
                "url": "https://vimeo.com/",
                "description": "Yüksek kaliteli videoları izleyebileceğiniz, özellikle yaratıcı profesyonellere yönelik video paylaşım platformu."
            },
            "Mega": {
                "url": "https://mega.nz/",
                "description": "Güvenlik ve gizlilik odaklı, uçtan uca şifreleme sağlayan bulut depolama ve dosya paylaşım hizmeti."
            },
            "WeTransfer": {
                "url": "https://wetransfer.com/",
                "description": "Büyük dosyaların hızlı ve kolay bir şekilde paylaşılmasını sağlayan dosya transfer servisi."
            },
            "Amazon Drive": {
                "url": "https://www.amazon.com/clouddrive",
                "description": "Amazon tarafından sunulan bulut depolama hizmeti, fotoğraf ve dosyalarınızı saklamanızı sağlar."
            },
            "iCloud": {
                "url": "https://www.icloud.com/",
                "description": "Apple’ın bulut hizmeti, cihazlar arasında veri senkronizasyonu ve dosya depolama imkanı sunar."
            },
            "Dailymotion": {
                "url": "https://www.dailymotion.com/",
                "description": "Video izleme ve paylaşma platformu, popüler içerik ve medya kuruluşlarına ait videoları barındırır."
            },
            "Zippyshare": {
                "url": "https://www.zippyshare.com/",
                "description": "Ücretsiz ve hızlı dosya paylaşımı sağlayan bir platform."
            },
            "Youku": {
                "url": "https://www.youku.com/",
                "description": "Çin merkezli popüler video paylaşım platformu."
            },
            "Twitch": {
                "url": "https://www.twitch.tv/",
                "description": "Canlı yayın platformu, özellikle oyun yayıncıları ve izleyicileri için popüler bir mecra."
            },
            "BitChute": {
                "url": "https://www.bitchute.com/",
                "description": "Video paylaşım platformu, kullanıcı tarafından oluşturulmuş içerikleri barındırır."
            }
        },
        "Cloud VPS": {
            "PQ Hosting": {
                "url": "https://pq.hosting/tr/",
                "description": "Türkiye merkezli web hosting ve bulut sunucu hizmetleri sunan bir platform."
            },
            "Oracle": {
                "url": "https://www.oracle.com/tr/",
                "description": "Küresel çapta yazılım, bulut çözümleri ve enterprise yazılım ürünleri sunan lider bir teknoloji şirketi."
            },
            "Microsoft Azure": {
                "url": "https://azure.microsoft.com/en-gb/free/search/?ef_id=_k_Cj0KCQjw6oi4BhD1ARIsAL6pox0ELbtw_6BLj4984Zg9_Zdm3iYHYaFGZbc-j6qExsuNunw9q0KTZAgaAsjMEALw_wcB_k_&OCID=AIDcmmyckrgvvo_SEM__k_Cj0KCQjw6oi4BhD1ARIsAL6pox0ELbtw_6BLj4984Zg9_Zdm3iYHYaFGZbc-j6qExsuNunw9q0KTZAgaAsjMEALw_wcB",
                "description": "Microsoft tarafından sunulan bulut hizmetleri platformu."
            },
            "Amazon Web Services (AWS)": {
                "url": "https://aws.amazon.com/tr/free/?gclid=Cj0KCQjw6oi4BhD1ARIsAL6pox0X4k5P_pHyyE80lf3wxOixCHs8DKEE5F5b09gNaQ8sh1n9HtCNXOcaAsIOEALw_wcB&trk=b1a97224-618d-4e7a-9343-f47f4d8b9c2a&sc_channel=ps&ef_id=Cj0KCQjw6oi4BhD1ARIsAL6pox0X4k5P_pHyyE80lf3wxOixCHs8DKEE5F5b09gNaQ8sh1n9HtCNXOcaAsIOEALw_wcB:G:s&s_kwcid=AL!4422!3!686765865308!e!!g!!azure!20922276178!160333137791",
                "description": "Amazon tarafından sunulan geniş kapsamlı bulut bilişim hizmetleri."
            },
            "Google Cloud": {
                "url": "https://cloud.google.com",
                "description": "Google tarafından sunulan bulut hizmetleri platformu, çeşitli bulut bilişim çözümleri sunar."
            },
            "ScalaHosting": {
                "url": "https://www.scalahosting.com/cloud-servers-wsp.html?a_aid=websiteplanet&&data1=eyJwaWQiOiIzfDE3MjgyMDIzMDAyNzYiLCJjaWQiOiIzfDE3MjgyMDIzMDAyNzZ8MXw0MDIyNDEiLCAicyI6IjMifQ",
                "description": "Web hosting ve bulut sunucu çözümleri sunan bir hizmet sağlayıcı."
            },
            "Kamatera": {
                "url": "https://try.kamatera.com/1mvps/?tcampaign=35213_486170_eyJwaWQiOiIzfDE3MjgyMDIzMDAyNzYiLCJjaWQiOiIzfDE3MjgyMDIzMDAyNzZ8Mnw4MTI1MTQiLCAicyI6IjMifQ&afp=eyJwaWQiOiIzfDE3MjgyMDIzMDAyNzYiLCJjaWQiOiIzfDE3MjgyMDIzMDAyNzZ8Mnw4MTI1MTQiLCAicyI6IjMifQ&bta=35213&nci=5740",
                "description": "Özelleştirilebilir bulut sunucu hizmetleri sunan global bir sağlayıcı."
            },
            "Ionos by 1&1": {
                "url": "https://www.ionos.com/servers/vps?transaction_id=1028ce57f42dd544e2b51c615ac869&itc=RP0VPYCQ-9ZQWS5-0Q1429E&ac=OM.US.USt02K418213T7073a&affiliate_id=1033&utm_source=Webselenese+Ltd&utm_medium=affiliate&utm_campaign=AFF-US-VPS-CVPS-1033-----&utm_content=",
                "description": "Web hosting ve VPS hizmetleri sunan uluslararası bir firma."
            },
            "Hostinger": {
                "url": "https://www.hostinger.com/vps-hosting?utm_source=aff2271",
                "description": "Uygun fiyatlı web hosting ve VPS hizmetleri sunan popüler bir sağlayıcı."
            },
            "Liquid Web": {
                "url": "https://www.liquidweb.com/lp/managed-hosting-plans/?clickid=Tg005wUX%3AxyKUof1gbVb4SISUkCUpj3VA2bFQQ0&iradid=278394&irpid=480520&sharedid=&_ir=1&utm_medium=affiliate&utm_source=480520&irgwc=1",
                "description": "Yönetilen hosting, VPS ve özel sunucular sunan premium bir web hizmetleri sağlayıcı."
            },
            "FastComet": {
                "url": "https://www.fastcomet.com/cloud-vps-hosting",
                "description": "Çeşitli bulut ve VPS hosting çözümleri sunan bir web hizmetleri şirketi."
            },
            "A2 Hosting": {
                "url": "https://www.a2hosting.com/vps-hosting/managed/?aid=wsp&bid=94805ae8&data1=eyJwaWQiOiIzfDE3MjgyMDIzMDAyNzYiLCJjaWQiOiIzfDE3MjgyMDIzMDAyNzZ8OHw5NzM1MjgiLCAicyI6IjMifQ",
                "description": "Hız odaklı ve kullanıcı dostu web hosting hizmetleri sunan bir firma."
            },
            "InterServer": {
                "url": "https://www.interserver.net/vps/?id=505863&sid=eyJwaWQiOiIzfDE3MjgyMDIzMDAyNzYiLCJjaWQiOiIzfDE3MjgyMDIzMDAyNzZ8OXw5MDE2NDIiLCAicyI6IjMifQ",
                "description": "Web hosting, VPS ve özel sunucular sunan bir web hizmetleri sağlayıcı."
            },
            "Cloudways": {
                "url": "https://www.cloudways.com/en/?id=315088&data1=eyJwaWQiOiIzfDE3MjgyMDIzMDAyNzYiLCJjaWQiOiIzfDE3MjgyMDIzMDAyNzZ8MTB8MjM3MTI5IiwgInMiOiIzIn0",
                "description": "Kolay kullanımlı bulut hosting platformu, çeşitli bulut sağlayıcılarını tek bir arayüzde birleştirir."
            },
            "VPS.com.tr": {
                "url": "https://www.vps.com.tr",
                "description": "Türkiye merkezli VPS hosting çözümleri sunan bir hizmet sağlayıcı."
            },
            "DigitalOcean": {
                "url": "https://www.digitalocean.com/",
                "description": "Kullanıcı dostu arayüzü ve uygun fiyatlı bulut sunucu çözümleri ile bilinen bir sağlayıcı."
            },
            "Vultr": {
                "url": "https://www.vultr.com/",
                "description": "Yüksek performanslı bulut sunucular sunan ve dünya genelinde veri merkezlerine sahip bir hizmet sağlayıcı."
            },
            "Linode": {
                "url": "https://www.linode.com/",
                "description": "Uygun fiyatlı ve ölçeklenebilir bulut sunucu hizmetleri sunan popüler bir VPS sağlayıcısı."
            },
            "Hetzner": {
                "url": "https://www.hetzner.com/",
                "description": "Almanya merkezli, yüksek performanslı ve uygun fiyatlı VPS hizmetleri sunan bir sağlayıcı."
            },
            "OVHcloud": {
                "url": "https://www.ovhcloud.com/",
                "description": "Avrupa merkezli büyük bulut sağlayıcısı, VPS ve özel sunucu çözümleri sunar."
            },
            "Kinsta": {
                "url": "https://kinsta.com/",
                "description": "Yönetilen WordPress hosting ve bulut sunucu çözümleri sunan, performans odaklı bir platform."
            },
            "Namecheap": {
                "url": "https://www.namecheap.com/hosting/vps/",
                "description": "Alan adı kaydı ve VPS hizmetleri sunan uygun fiyatlı bir hizmet sağlayıcı."
            },
            "UpCloud": {
                "url": "https://upcloud.com/",
                "description": "Düşük gecikme süreleri ve yüksek performans sunan bulut VPS çözümleri."
            },
            "TurnKey Internet": {
                "url": "https://turnkeyinternet.net/",
                "description": "Bulut sunucu, web hosting ve VPS çözümleri sunan bir sağlayıcı."
            },
            "Greengeeks": {
                "url": "https://www.greengeeks.com/vps-hosting",
                "description": "Çevre dostu web hosting ve VPS hizmetleri sunan bir sağlayıcı."
            }
        },
        "AI Araçları": {
            "GPT-4 Bing Sohbet": {
                "url": "https://www.bing.com/search?form=MY0291&OCID=MY0291&q=Bing+AI&showconv=1",
                "description": "Microsoft’un Bing arama motoru üzerinden GPT-4 tabanlı sohbet aracı."
            },
            "Claude": {
                "url": "https://claude.ai/new",
                "description": "Yapay zeka destekli bir yazma ve içerik üretme aracı."
            },
            "Aithor": {
                "url": "https://aithor.com/tr-tr",
                "description": "İçerik oluşturma ve yazı yazma sürecini hızlandıran AI tabanlı platform."
            },
            "Devin": {
                "url": "https://preview.devin.ai",
                "description": "AI destekli geliştirici asistanı, yazılımcılara projelerinde yardımcı olur."
            },
            "Bard": {
                "url": "https://bard.google.com/",
                "description": "Google tarafından geliştirilen yapay zeka destekli sohbet ve yazma aracı."
            },
            "Perplexity AI": {
                "url": "https://www.perplexity.ai/?utm_source=instagram&utm_medium=eraysirin",
                "description": "Yapay zeka destekli hızlı bilgi arama ve soru yanıtlama platformu."
            },
            "AI Detector": {
                "url": "https://www.scribbr.com/ai-detector/",
                "description": "Yapay zeka tarafından üretilen içerikleri tespit etmek için kullanılan araç."
            },
            "Sage - Poe": {
                "url": "https://poe.com/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "Poe platformunda sunulan Sage, AI tabanlı bir sohbet aracı."
            },
            "ChatGPT": {
                "url": "https://chat.openai.com/chat",
                "description": "OpenAI'ın geliştirdiği GPT-4 tabanlı popüler sohbet aracı."
            },
            "OpenAI API": {
                "url": "https://platform.openai.com/",
                "description": "OpenAI’ın API hizmeti, geliştiricilere AI çözümlerini uygulamalarına entegre etme imkanı sunar."
            },
            "Character.ai": {
                "url": "https://beta.character.ai/",
                "description": "Kullanıcıların farklı karakterlerle sohbet edebildiği yapay zeka platformu."
            },
            "Google Lens": {
                "url": "https://lens.google.com/search?ep=gisbubb&hl=tr",
                "description": "Görseller üzerinden nesneleri tanıma ve arama yapma imkanı sunan Google aracı."
            },
            "Futurepedia": {
                "url": "https://www.futurepedia.io/",
                "description": "AI araçları ve teknolojilerine dair en son yeniliklerin paylaşıldığı platform."
            },
            "DropYourAI": {
                "url": "https://www.dropyourai.com/",
                "description": "Yapay zeka projelerinin paylaşıldığı ve geliştirildiği bir topluluk platformu."
            },
            "You.com": {
                "url": "https://you.com/search?q=who+are+you&fromSearchBar=true",
                "description": "Kişiselleştirilebilir yapısıyla kullanıcı odaklı arama motoru."
            },
            "Replit": {
                "url": "https://replit.com",
                "description": "Online kodlama ve yazılım geliştirme platformu, çeşitli programlama dillerini destekler."
            },
            "Jasper": {
                "url": "https://app.jasper.ai",
                "description": "AI tabanlı içerik üretme ve yazı yazma aracı."
            },
            "Writesonic": {
                "url": "https://app.writesonic.com/library/abe0a94e-edc4-4b3d-b7dc-481626fbb429/all",
                "description": "AI destekli içerik yazma platformu, blog ve pazarlama yazıları oluşturur."
            },
            "Colab": {
                "url": "https://colab.research.google.com",
                "description": "Google tarafından sunulan bulut tabanlı Python çalışma ortamı."
            },
            "Studyable": {
                "url": "https://studyable.app/chat",
                "description": "Eğitim ve öğrenme amaçlı AI destekli soru yanıtlama aracı."
            },
            "Parabrain": {
                "url": "https://www.parabrain.ai",
                "description": "AI destekli otomasyon ve analiz platformu, iş süreçlerini iyileştirir."
            },
            "tinywow": {
                "url": "https://tinywow.com",
                "description": "PDF, video ve diğer dosyaları işleyebilen çevrimiçi araç."
            },
            "Contentbot": {
                "url": "https://contentbot.ai/app/",
                "description": "AI destekli içerik üretme ve pazarlama aracı."
            },
            "EditPad": {
                "url": "https://www.editpad.org/tool/tr/article-rewriter",
                "description": "Metinleri yeniden yazma ve optimize etme aracı."
            },
            "Typeset": {
                "url": "https://typeset.io/search?q=Teknoloji%20ve%20Toplum",
                "description": "Akademik ve profesyonel yazıları düzenleyen ve biçimlendiren platform."
            },
            "Jenni AI": {
                "url": "https://jenni.ai",
                "description": "AI destekli yazma aracı, akademik ve yaratıcı yazılar için uygundur."
            },
            "Awesome GPT": {
                "url": "https://awesomegpt.vip",
                "description": "GPT-3 ve GPT-4 ile metin oluşturma ve içerik üretme aracı."
            },
            "Automate Excel": {
                "url": "https://www.automateexcel.com/formula-generator-ai-bot/",
                "description": "Excel formüllerini AI kullanarak otomatik oluşturma aracı."
            },
            "GPT Excel": {
                "url": "https://gptexcel.uk",
                "description": "Excel tabloları için GPT destekli formül üretme aracı."
            },
            "Anakin AI": {
                "url": "https://app.anakin.ai/discover",
                "description": "Fiyat analizi ve otomasyon için yapay zeka tabanlı bir çözüm."
            },
            "Bypass GPT": {
                "url": "https://bypassgpt.ai",
                "description": "GPT tabanlı içerikleri analiz eden ve tespit eden araç."
            },
            "Convertio": {
                "url": "https://convertio.co/tr/",
                "description": "Dosya formatlarını çevrim içi olarak dönüştürme aracı."
            },
            "GPT Inf": {
                "url": "https://app.gptinf.com",
                "description": "Yapay zeka destekli içerik oluşturma platformu."
            },
            "Image to text": {
                "url": "https://www.imagetotext.info",
                "description": "Görsellerden metin çıkarma aracı."
            },
            "Humbot AI": {
                "url": "https://humbot.ai",
                "description": "Eğitim ve öğrenim için AI destekli kişisel asistan."
            },
            "Research Rabbit": {
                "url": "https://researchrabbitapp.com/home",
                "description": "Araştırma kaynaklarını organize eden ve keşfetmenizi sağlayan AI aracı."
            },
            "Elicit": {
                "url": "https://elicit.com/notebook/b110a893-51f3-4ac4-b2ad-e0c5db03b2c7",
                "description": "Bilimsel makaleler ve araştırmalar için AI destekli literatür tarama aracı."
            },
            "Scite AI": {
                "url": "https://scite.ai/assistant",
                "description": "Bilimsel makaleler için alıntı ve referans doğrulama aracı."
            },
            "Text Cortex": {
                "url": "https://app.textcortex.com",
                "description": "Yapay zeka destekli yazı ve içerik oluşturma platformu."
            },
            "Zero GPT": {
                "url": "https://www.zerogpt.com",
                "description": "Yapay zeka tarafından üretilen metinleri tespit etme aracı."
            },
            "Runway ML": {
                "url": "https://runwayml.com/",
                "description": "Video ve medya içerikleri oluşturmak için AI destekli araçlar sunan platform."
            },
            "Copy.ai": {
                "url": "https://www.copy.ai/",
                "description": "Metin içerikleri oluşturmak için kullanılan AI destekli içerik üretme aracı."
            },
            "Synthesia": {
                "url": "https://www.synthesia.io/",
                "description": "Yapay zeka ile insan avatarları oluşturarak video içerikleri üretmenizi sağlayan platform."
            },
            "Lumen5": {
                "url": "https://www.lumen5.com/",
                "description": "Blog yazıları ve metinlerden otomatik olarak video oluşturmanıza imkan veren AI platformu."
            },
            "Descript": {
                "url": "https://www.descript.com/",
                "description": "Video ve ses düzenleme için yapay zeka destekli bir platform."
            },
            "DeepL Write": {
                "url": "https://www.deepl.com/write",
                "description": "Yapay zeka destekli yazı düzenleme ve geliştirme aracı."
            },
            "Surfer SEO": {
                "url": "https://surferseo.com/",
                "description": "İçeriklerinizi SEO uyumlu hale getiren yapay zeka destekli bir araç."
            },
            "Krisp.ai": {
                "url": "https://krisp.ai/",
                "description": "Gürültü engelleme ve ses düzenleme için yapay zeka destekli bir araç."
            },
            "MidJourney": {
                "url": "https://www.midjourney.com/",
                "description": "Yapay zeka ile sanat ve görseller oluşturmanıza imkan sağlayan platform."
            },
            "Sembly AI": {
                "url": "https://www.sembly.ai/",
                "description": "Toplantılarınızı analiz eden ve özetleyen yapay zeka destekli bir araç."
            }
        },
                "Manga ve Anime": {
            "Seri Manga": {
                "url": "https://serimanga.com/",
                "description": "Popüler ve güncel manga serilerini Türkçe olarak okuyabileceğiniz bir platform."
            },
            "MangaDenizi": {
                "url": "https://www.mangadenizi.com/",
                "description": "Manga severler için geniş bir arşiv sunan Türkçe manga okuma sitesi."
            },
            "Sadscans": {
                "url": "https://www.sadscans.com/",
                "description": "Çeşitli manga serilerinin Türkçe çevirilerini sağlayan bir platform."
            },
            "One Piece - Tortuga Çeviri": {
                "url": "https://tortuga-ceviri.com/",
                "description": "One Piece serisi için Türkçe çeviri sunan fan çeviri sitesi."
            },
            "One Piece - Sad Scans": {
                "url": "https://one-piece-sadscans.com/",
                "description": "One Piece mangasının Türkçe çevirisini sağlayan Sad Scans'ın özel sitesi."
            },
            "One Piece Türkiye Fan Sayfası": {
                "url": "https://onepieceturkiye.com/",
                "description": "One Piece severler için haberler, bölümler ve güncellemeler içeren fan sitesi."
            },
            "Türk Anime TV": {
                "url": "https://turkanimetv.com/",
                "description": "Popüler animelerin Türkçe altyazılı olarak izlenebileceği anime platformu."
            },
            "One Piece İzle": {
                "url": "https://onepieceizle.com/",
                "description": "One Piece animelerini Türkçe altyazılı veya dublajlı olarak izleme imkanı sunan site."
            },
            "One Piece Manga Oku": {
                "url": "https://onepiece-mangaoku.com/",
                "description": "One Piece mangasından bölümleri çevrimiçi olarak Türkçe okuyabileceğiniz site."
            }
        },
        "Alışveriş Siteleri": {
            "Hepsiburada": {
                "url": "https://www.hepsiburada.com/",
                "description": "Türkiye'nin en büyük e-ticaret platformlarından biri, geniş ürün yelpazesi sunar."
            },
            "Trendyol": {
                "url": "https://www.trendyol.com/",
                "description": "Moda, elektronik, ev ürünleri ve daha fazlasını içeren popüler alışveriş sitesi."
            },
            "Sahibinden": {
                "url": "https://www.sahibinden.com/",
                "description": "İkinci el ve sıfır ürünlerin, emlak ve araç ilanlarının bulunduğu platform."
            },
            "AliExpress": {
                "url": "https://www.aliexpress.com/",
                "description": "Uygun fiyatlı ürünlerin bulunduğu uluslararası alışveriş sitesi."
            },
            "ÇiçekSepeti": {
                "url": "https://www.ciceksepeti.com/",
                "description": "Çiçek, hediye ve çeşitli kişisel ürünler sunan çevrimiçi alışveriş sitesi."
            },
            "Letgo": {
                "url": "https://www.letgo.com/",
                "description": "İkinci el eşya alım satımı için kullanılan popüler platform."
            },
            "Obilet": {
                "url": "https://www.obilet.com/",
                "description": "Otobüs ve uçak bileti alım hizmeti sunan çevrimiçi platform."
            },
            "n11": {
                "url": "https://www.n11.com/",
                "description": "Geniş ürün yelpazesiyle e-ticaret platformu."
            },
            "Banabikurye": {
                "url": "https://www.banabikurye.com/",
                "description": "Hızlı kurye hizmeti sunan çevrimiçi platform."
            },
            "Amazon Türkiye": {
                "url": "https://www.amazon.com.tr/",
                "description": "Dünyaca ünlü e-ticaret platformunun Türkiye versiyonu."
            },
            "Yemeksepeti": {
                "url": "https://www.yemeksepeti.com/",
                "description": "Çevrimiçi yemek siparişi platformu, restoranlar arası geniş seçenek sunar."
            },
            "Gift Finder": {
                "url": "https://www.uncommongoods.com/gift-finder/form",
                "description": "Hediye bulma konusunda yardımcı olan bir site."
            }
        },
        "Medya Platformları": {
            "Netflix": {
                "url": "https://www.netflix.com/",
                "description": "Dünyanın önde gelen film ve dizi izleme platformu."
            },
            "Prime Video": {
                "url": "https://www.primevideo.com/",
                "description": "Amazon'un video içerik hizmeti, geniş film ve dizi yelpazesi sunar."
            },
            "BluTV": {
                "url": "https://www.blutv.com/",
                "description": "Türkçe içeriklerin yanı sıra yabancı dizilerin de yer aldığı yerli dijital platform."
            },
            "Sinemalar.com": {
                "url": "https://www.sinemalar.com/",
                "description": "Türkiye'deki film gösterimlerini ve sinema haberlerini takip edebileceğiniz site."
            },
            "Türkçe Altyazı": {
                "url": "https://turkcealtyazi.org/",
                "description": "Yabancı filmler ve diziler için Türkçe altyazı sağlayan topluluk platformu."
            },
            "Diziwatch": {
                "url": "https://diziwatch.com/",
                "description": "Popüler dizileri çevrimiçi izleyebileceğiniz bir platform."
            },
            "The Pirate Bay": {
                "url": "https://pirateproxy.live/",
                "description": "Torrent dosyalarının paylaşıldığı popüler bir platform."
            },
            "One Piece Tr Altyazılı İndir": {
                "url": "https://onepiece-tr-altyazili-indir.com/",
                "description": "One Piece animasyon serisini Türkçe altyazılı olarak indirmenize olanak tanır."
            },
            "Crunchyroll": {
                "url": "https://www.crunchyroll.com/",
                "description": "Anime izleyebileceğiniz, dünya çapında popüler olan bir video akış platformu."
            }
        },
        "Spor ve Maç Siteleri": {
            "Sporx": {
                "url": "https://www.sporx.com/",
                "description": "Türkiye ve dünya genelindeki spor haberlerini takip edebileceğiniz site."
            },
            "NTVSpor": {
                "url": "https://www.ntvspor.net/",
                "description": "Spor haberleri ve maç sonuçları sunan popüler Türk spor kanalı."
            },
            "Webaslan": {
                "url": "https://www.webaslan.com/",
                "description": "Galatasaray taraftarlarına yönelik haber ve yorum sitesi."
            },
            "Mackolik": {
                "url": "https://www.mackolik.com/",
                "description": "Canlı maç sonuçları ve spor haberleri sunan popüler platform."
            },
            "Nesine": {
                "url": "https://www.nesine.com/",
                "description": "İddaa ve spor bahisleri oynamaya imkan sağlayan platform."
            },
            "Transfermarkt": {
                "url": "https://www.transfermarkt.com.tr/",
                "description": "Futbolcuların transfer bilgileri, piyasa değerleri ve istatistiklerinin yer aldığı platform."
            },
            "NBA": {
                "url": "https://www.nba.com/",
                "description": "NBA maçları, haberler ve istatistikler hakkında bilgi alabileceğiniz resmi site."
            },
            "Beinsports": {
                "url": "https://beinsports.com.tr",
                "description": "Türkiye ve dünyadaki spor yayınlarını sunan televizyon kanalı ve çevrimiçi platform."
            },
            "Mackolik Canlı Sonuçlar": {
                "url": "https://www.mackolik.com/canli-sonuclar",
                "description": "Canlı maç sonuçları ve anlık istatistikler sunan platform."
            },
            "Misli": {
                "url": "https://www.misli.com",
                "description": "Spor bahisleri ve kupon oluşturma hizmeti sunan bir platform."
            },
            "İddaa": {
                "url": "https://www.iddaa.com",
                "description": "Türkiye'deki resmi spor bahis sitesi."
            },
            "ESPN": {
                "url": "https://www.espn.com/",
                "description": "Dünyanın dört bir yanındaki spor karşılaşmaları, haberler, canlı sonuçlar ve analizler sunan global platform."
            },
            "FlashScore": {
                "url": "https://www.flashscore.com/",
                "description": "Canlı maç sonuçları ve spor istatistikleri sunan uluslararası platform."
            },
            "BBC Sport": {
                "url": "https://www.bbc.com/sport",
                "description": "İngiltere merkezli spor haberleri ve canlı maç yayınları hakkında bilgi sunan platform."
            },
            "Goal": {
                "url": "https://www.goal.com/",
                "description": "Futbol haberleri, canlı sonuçlar ve maç özetleri sunan dünya çapında popüler futbol sitesi."
            },
            "FOTMOB": {
                "url": "https://www.fotmob.com/",
                "description": "Futbol odaklı canlı skorlar, istatistikler ve maç analizleri sunan bir platform."
            },
            "Eurosport": {
                "url": "https://www.eurosport.com/",
                "description": "Avrupa’daki spor etkinlikleri ve haberlerini takip edebileceğiniz platform."
            },
            "SofaScore": {
                "url": "https://www.sofascore.com/",
                "description": "Futbol, basketbol, tenis ve diğer sporlar için canlı skorlar ve analizler sunan platform."
            },
            "LiveScore": {
                "url": "https://www.livescore.com/",
                "description": "Futbol, tenis, basketbol ve daha fazlası için canlı skorlar ve anlık istatistikler sunan site."
            },
            "Sky Sports": {
                "url": "https://www.skysports.com/",
                "description": "İngiltere merkezli spor kanalı, futbol, kriket, golf gibi spor dallarından canlı yayınlar ve haberler sunar."
            },
            "Bleacher Report": {
                "url": "https://bleacherreport.com/",
                "description": "ABD merkezli spor haberleri, maç yorumları ve analizler sunan popüler bir platform."
            }
        },
        "Çeviri": {
            "Google Translate": {
                "url": "https://translate.google.com/",
                "description": "Farklı diller arasında hızlı çeviri yapabilen Google hizmeti."
            },
            "DeepL": {
                "url": "https://www.deepl.com/translator",
                "description": "Yüksek doğrulukta çeviri yapabilen bir yapay zeka çeviri aracı."
            },
            "Investing.com - USD TRY": {
                "url": "https://tr.investing.com/currencies/usd-try",
                "description": "Dolar ve Türk Lirası arasındaki güncel döviz kuru bilgilerini sunan finans sitesi."
            },
            "Free Online Translator": {
                "url": "https://www.onlinedoctranslator.com/",
                "description": "Çevrimiçi belgeleri anında farklı dillere çevirmenizi sağlayan platform."
            },
            "Yandex Translate": {
                "url": "https://translate.yandex.com/",
                "description": "Yandex'in sunduğu çeviri hizmeti, metin ve belgeleri birden fazla dile çevirebilir."
            },
            "Bing Translator": {
                "url": "https://www.bing.com/translator",
                "description": "Microsoft tarafından sağlanan çevrimiçi çeviri hizmeti."
            },
            "Babylon": {
                "url": "https://translation.babylon-software.com/",
                "description": "Metin ve belge çevirisi yapan çevrimiçi platform."
            },
            "Collins Dictionary": {
                "url": "https://www.collinsdictionary.com/translator",
                "description": "Collins sözlüğü tarafından sunulan çeviri ve kelime anlamı hizmeti."
            },
            "Reverso": {
                "url": "https://www.reverso.net/text_translation.aspx",
                "description": "Çevrimiçi metin çeviri hizmeti ve dil öğrenme aracı."
            },
            "iTranslate": {
                "url": "https://www.itranslate.com/",
                "description": "Metin, ses ve web sayfalarını farklı dillere çevirebileceğiniz mobil uyumlu çeviri platformu."
            }
        },
        "Mühendislik Araçlar": {
            "Steam Engine Plans": {
                "url": "https://npmccabe.tripod.com/steam.htm",
                "description": "Buhar motoru tasarımlarına dair bilgi ve planlar sunan bir kaynak."
            },
            "Otto DIY": {
                "url": "https://www.ottodiy.com",
                "description": "Kendi robotunuzu yapmanızı sağlayan açık kaynaklı robotik platform."
            },
            "iFixit": {
                "url": "https://tr.ifixit.com",
                "description": "Elektronik cihazlar için onarım kılavuzları ve araç gereçleri sunan bir platform."
            },
            "Multisim Live": {
                "url": "https://www.multisim.com/",
                "description": "Çevrimiçi devre simülasyonu ve analiz aracı, elektronik devre tasarımı için idealdir."
            },
            "Dystr": {
                "url": "https://dystr.com/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "Elektronik ürünler için envanter yönetimi ve parça bulma aracı."
            },
            "The Engineering Projects": {
                "url": "https://www.theengineeringprojects.com/",
                "description": "Elektronik ve yazılım projeleri için kaynaklar ve eğitimler sunan site."
            },
            "Tindie": {
                "url": "https://www.tindie.com/",
                "description": "Maker’lar için elektronik ürünler ve projeler sunan bir çevrimiçi mağaza."
            },
            "SUNNY DESIGN": {
                "url": "https://sunny-design.com/",
                "description": "Güneş enerjisi sistemleri tasarımı ve simülasyonu sağlayan bir yazılım."
            },
            "ElektrikBilim": {
                "url": "https://elektrikbilim.com/",
                "description": "Elektrik mühendisliği ile ilgili dersler ve projeler hakkında bilgi veren bir platform."
            },
            "Flux": {
                "url": "https://www.flux.ai/",
                "description": "Elektronik devre tasarımı ve simülasyonu için çevrimiçi bir platform."
            },
            "Digi-Key": {
                "url": "https://www.digikey.com/en/resources/conversion-calculators/conversion-calculator-low-pass-and-high-pass-filter",
                "description": "Elektronik bileşenler ve filtre tasarımı için hesaplamalar yapabileceğiniz bir platform."
            },
            "Falstad Circuit Simulator": {
                "url": "https://www.falstad.com/circuit/",
                "description": "Elektronik devre simülasyonu yapabileceğiniz, kullanımı kolay bir çevrimiçi araç."
            },
            "Component Search Engine": {
                "url": "https://componentsearchengine.com",
                "description": "Elektronik bileşen araması yapmanızı sağlayan veri tabanı."
            },
            "Integral Calculator": {
                "url": "https://calculator-integral.com/fourier-transform-calculator",
                "description": "Fourier dönüşüm hesaplamaları için çevrimiçi bir hesaplama aracı."
            },
            "Devre Okulu": {
                "url": "https://devreokulu.com/DirencHesaplama.html",
                "description": "Elektronik bileşenlerin hesaplanması ve devre tasarımı için Türkçe bir eğitim platformu."
            },
            "32x8": {
                "url": "http://www.32x8.com/index.html",
                "description": "Mikrodenetleyici projeleri ve elektronik devre tasarımı hakkında bilgi sunan bir site."
            },
            "Charlie Coleman": {
                "url": "https://www.charlie-coleman.com/experiments/kmap/",
                "description": "Karnaugh haritası hesaplamaları ve Boolean cebiri için bir kaynak."
            },
            "Boolean Algebra": {
                "url": "https://www.boolean-algebra.com/kmap/",
                "description": "Boolean cebiri ve Karnaugh haritası çözümleri için çevrimiçi bir araç."
            },
            "SHURA Energy Transition Center": {
                "url": "https://shura.org.tr/enerji-donusumu/elektrik-sektoru/",
                "description": "Türkiye’nin enerji dönüşümü ve elektrik sektörü hakkında bilgiler sunan bir araştırma merkezi."
            },
            "PartsBox": {
                "url": "https://partsbox.com/tr/ecdb.html",
                "description": "Elektronik bileşen envanteri yönetimi ve proje takibi için bir platform."
            },
            "EBSCO Engineering": {
                "url": "https://www.ebsco.com/tr-tr/sirketler/sektorler/muhendislik",
                "description": "Mühendislik alanındaki akademik makaleler ve teknik raporlar için veri tabanı."
            },
            "EE Times": {
                "url": "https://www.eetimes.com/?",
                "description": "Elektronik mühendisliği ve teknoloji alanında haberler ve gelişmeler sunan site."
            },
            "University of Manchester Library - EEE Databases": {
                "url": "https://subjects.library.manchester.ac.uk/eee/databases/",
                "description": "Elektrik mühendisliği ve elektronikle ilgili akademik veri tabanlarına erişim sunan üniversite kütüphanesi."
            },
            "Fibrelite - Data Centres": {
                "url": "https://fibrelite.com/data-centres/?ppc_keyword=data&gad_source=1&gclid=CjwKCAjwmrqzBhAoEiwAXVpgojoraIh47F5ryrAZ0Rqzuhor64g1vfCxiOmRwSfUHcZL4JlMldgadxoCuZoQAvD_BwE",
                "description": "Veri merkezleri için fiber optik çözümler sunan bir platform."
            },
            "EnggDatabase": {
                "url": "https://enggdatabase.com",
                "description": "Mühendislik alanında proje kaynakları ve teknik bilgiler sunan veri tabanı."
            },
            "TCNJ Library - Engineering Databases": {
                "url": "https://library.tcnj.edu/research-help/search-tools/articles/engineering-databases/",
                "description": "Mühendislik ile ilgili veri tabanlarına erişim sağlayan kütüphane kaynakları."
            },
            "EBSCO Engineering Source": {
                "url": "https://www.ebsco.com/products/research-databases/engineering-source",
                "description": "Mühendislik alanındaki akademik makaleler ve araştırmalara erişim sağlayan veri tabanı."
            },
            "AllDatasheet": {
                "url": "https://www.alldatasheet.com/category/index.jsp?sSearchword=Electronic%20datasheet&gad_source=1&gclid=CjwKCAjwmrqzBhAoEiwAXVpgohVB_Uc88hGcgEboxC6OWtBVJDD2Or87m1gCWXYQsCcYtjB-dS-VvRoCevgQAvD_BwE",
                "description": "Elektronik bileşenlerin veri sayfalarına erişim sunan veri tabanı."
            },
            "Embedded": {
                "url": "http://www.embedded.com",
                "description": "Gömülü sistemler ve yazılımlar hakkında güncel haberler ve projeler."
            },
            "Electronic Products": {
                "url": "http://www.electronicproducts.com",
                "description": "Elektronik ürünler ve yenilikler hakkında haber ve incelemeler sunan site."
            },
            "Electronic Design": {
                "url": "https://www.electronicdesign.com",
                "description": "Elektronik tasarımı ve mühendislik çözümleri için kaynaklar sunan platform."
            },
            "EE World Online": {
                "url": "https://www.eeworldonline.com",
                "description": "Elektronik mühendisliği alanında haberler ve gelişmeleri takip edebileceğiniz bir site."
            },
            "Informa": {
                "url": "https://www.informa.com",
                "description": "Global bilgi ve içerik sağlayıcı, mühendislik ve teknoloji üzerine içerikler sunar."
            },
            "Tinaja": {
                "url": "https://tinaja.com",
                "description": "Don Lancaster tarafından sağlanan elektronik mühendisliği kaynakları ve projeleri."
            },
            "Element14 Community": {
                "url": "https://community.element14.com/#pifragment-12485=6",
                "description": "Elektronik mühendisliği ve maker toplulukları için forum ve kaynaklar."
            },
            "Nuts & Volts": {
                "url": "https://www.nutsvolts.com",
                "description": "Elektronik hobileri ve projeleri için popüler bir dergi ve topluluk."
            },
            "Circuit Cellar": {
                "url": "https://circuitcellar.com",
                "description": "Gömülü sistemler ve elektronik tasarımlar üzerine odaklanan teknik bir dergi."
            },
            "HugeDomains - EmbeddedCommunity": {
                "url": "https://www.hugedomains.com/domain_profile.cfm?d=embeddedcommunity.com",
                "description": "Gömülü sistemler topluluğu için kaynaklar sağlayan platform."
            },
            "Electronics Weekly": {
                "url": "https://www.electronicsweekly.com",
                "description": "Elektronik mühendisliği ve teknoloji dünyasındaki en son gelişmeleri sunan haber kaynağı."
            },
            "Design News": {
                "url": "https://www.designnews.com",
                "description": "Mühendislik tasarımı, elektronik ve mekanik alanında haberler ve teknik bilgiler sunan site."
            },
            "Mathpix": {
                "url": "https://mathpix.com",
                "description": "El yazısını matematik denklemlerine dönüştüren çevrimiçi araç."
            },
            "Malzeme Bilimi": {
                "url": "https://malzemebilimi.net",
                "description": "Malzeme bilimi alanında eğitim ve araştırma kaynakları sunan Türkçe bir platform."
            },
            "Elektrik Port": {
                "url": "https://www.elektrikport.com",
                "description": "Elektrik mühendisliği alanında haberler, projeler ve teknik bilgiler sunan site."
            },
            "320 Volt": {
                "url": "https://320volt.com",
                "description": "Elektronik devre tasarımları, projeler ve DIY elektronik hakkında Türkçe kaynaklar sunan bir platform."
            },
            "Grabcad": {
                "url": "https://grabcad.com/library",
                "description": "Mühendisler için ücretsiz CAD modelleri ve tasarım paylaşım platformu."
            },
            "PCBWay": {
                "url": "https://www.pcbway.com/",
                "description": "PCB üretimi ve prototip hizmetleri sunan bir platform."
            },
            "Hackaday": {
                "url": "https://hackaday.com/",
                "description": "Maker ve mühendis toplulukları için inovatif projeler ve elektronik hack'ler sunan site."
            },
            "SimScale": {
                "url": "https://www.simscale.com/",
                "description": "Bulut tabanlı mühendislik simülasyon platformu, yapısal ve termal analizler için kullanılır."
            },
            "MATLAB Central": {
                "url": "https://www.mathworks.com/matlabcentral/",
                "description": "MATLAB kullanıcı topluluğu, projeler ve kod örnekleri için kaynaklar sunar."
            },
            "FreeCAD": {
                "url": "https://www.freecadweb.org/",
                "description": "Ücretsiz ve açık kaynaklı 3D modelleme yazılımı, mühendislik projeleri için uygundur."
            },
            "Fritzing": {
                "url": "https://fritzing.org/",
                "description": "Elektronik devre tasarımı yapabileceğiniz açık kaynaklı yazılım, özellikle breadboard projeleri için kullanışlıdır."
            },
            "Zulko’s Video Processing Python Libraries": {
                "url": "https://zulko.github.io/moviepy/",
                "description": "Python tabanlı video ve ses işleme kütüphaneleri, görsel veri işleme projeleri için uygundur."
            },
            "Thingiverse": {
                "url": "https://www.thingiverse.com/",
                "description": "3D yazıcılar için ücretsiz modeller sunan ve paylaşım yapılan bir platform."
            },
            "Onshape": {
                "url": "https://www.onshape.com/",
                "description": "Bulut tabanlı CAD tasarım platformu, ekip tabanlı mühendislik projeleri için kullanılır."
            },
            "Tinkercad": {
                "url": "https://www.tinkercad.com/",
                "description": "Basit 3D tasarımlar oluşturmak için kullanılan ücretsiz çevrimiçi CAD aracı."
            },
            "KiCad": {
                "url": "https://www.kicad.org/",
                "description": "Açık kaynaklı PCB tasarımı ve elektronik devre şemaları oluşturmak için kullanılan profesyonel yazılım."
            },
            "EasyEDA": {
                "url": "https://easyeda.com/",
                "description": "Çevrimiçi PCB ve elektronik devre tasarım aracı, bileşen bulma ve simülasyon imkanı sunar."
            },
            "Arduino": {
                "url": "https://www.arduino.cc/",
                "description": "Arduino projeleri ve bileşenlerine yönelik bilgiler ve topluluk desteği sunan platform."
            },
            "GrabCAD Workbench": {
                "url": "https://grabcad.com/workbench",
                "description": "Mühendisler için işbirliği yapılabilecek bulut tabanlı CAD yönetim platformu."
            },
            "Octopart": {
                "url": "https://octopart.com/",
                "description": "Elektronik bileşenlerin stok, fiyat ve teknik özelliklerini arayabileceğiniz geniş bir veri tabanı."
            },
            "SimulationX": {
                "url": "https://www.simulationx.com/",
                "description": "Mekanik, elektrik, hidrolik ve termal sistemlerin simülasyonunu sağlayan profesyonel yazılım."
            },
            "Fusion 360": {
                "url": "https://www.autodesk.com/products/fusion-360/overview",
                "description": "CAD, CAM ve CAE işlevlerini bir araya getiren hepsi bir arada mühendislik yazılımı."
            },
            "Altium Designer": {
                "url": "https://www.altium.com/",
                "description": "PCB tasarımı için profesyonel bir yazılım, elektronik devre şemaları ve simülasyon özellikleri sunar."
            },
            "SolidWorks": {
                "url": "https://www.solidworks.com/",
                "description": "CAD yazılımı, mekanik mühendisliği tasarımı için yaygın olarak kullanılır."
            },
            "ANSYS": {
                "url": "https://www.ansys.com/",
                "description": "Yapısal, termal ve akışkan dinamiği analizleri için mühendislik simülasyon yazılımı."
            },
            "COMSOL Multiphysics": {
                "url": "https://www.comsol.com/",
                "description": "Çok çeşitli mühendislik simülasyonlarını destekleyen güçlü bir yazılım."
            },
            "OpenSCAD": {
                "url": "https://www.openscad.org/",
                "description": "3D modelleme ve CAD tasarımı için ücretsiz ve açık kaynaklı bir yazılım."
            },
            "FreePCB": {
                "url": "http://www.freepcb.com/",
                "description": "PCB tasarımı yapmak için ücretsiz ve kullanımı kolay bir yazılım."
            },
            "MechDesigner": {
                "url": "https://www.psmotion.com/mechdesigner",
                "description": "Mekanik sistemler ve makineler için CAD tasarım ve simülasyon aracı."
            },
            "Proteus": {
                "url": "https://www.labcenter.com/",
                "description": "Elektronik devre simülasyonu ve PCB tasarımı için kullanılan profesyonel bir yazılım."
            },
            "LTspice": {
                "url": "https://www.analog.com/en/design-center/design-tools-and-calculators/ltspice-simulator.html",
                "description": "Elektronik devre simülasyonu için güçlü bir SPICE tabanlı simülasyon aracı."
            },
            "LibreCAD": {
                "url": "https://librecad.org/",
                "description": "2D CAD tasarımı için ücretsiz ve açık kaynaklı bir yazılım."
            },
            "PCB123": {
                "url": "https://www.pcb123.com/",
                "description": "PCB tasarımı ve üretimi için ücretsiz bir CAD yazılımı."
            },
            "Siemens NX": {
                "url": "https://www.plm.automation.siemens.com/global/en/products/nx/",
                "description": "Ürün tasarımı, simülasyon ve üretim için kullanılan bir CAD/CAM/CAE yazılımı."
            },
            "Creo": {
                "url": "https://www.ptc.com/en/products/cad/creo",
                "description": "Parametrik 3D CAD modelleme için profesyonel bir mühendislik yazılımı."
            },
            "OrCAD": {
                "url": "https://www.orcad.com/",
                "description": "PCB tasarımı ve elektronik devre simülasyonu için kapsamlı bir yazılım."
            },
            "SketchUp": {
                "url": "https://www.sketchup.com/",
                "description": "3D modelleme ve tasarım yapmak için kullanılan kullanıcı dostu bir yazılım."
            },
            "OpenModelica": {
                "url": "https://www.openmodelica.org/",
                "description": "Sistem modelleme ve simülasyon için açık kaynaklı bir mühendislik yazılımı."
            },
            "CloudCalc": {
                "url": "https://www.cloudcalc.com/",
                "description": "Çelik yapılar ve inşaat mühendisliği için bulut tabanlı mühendislik hesaplama aracı."
            },
            "GeoGebra": {
                "url": "https://www.geogebra.org/",
                "description": "Matematik ve mühendislik hesaplamaları için açık kaynaklı bir yazılım."
            },
            "Engineering Toolbox": {
                "url": "https://www.engineeringtoolbox.com/",
                "description": "Mühendisler için hesaplamalar, çizelgeler ve teknik bilgi sağlayan bir platform."
            },
            "Abaqus": {
                "url": "https://www.3ds.com/products-services/simulia/products/abaqus/",
                "description": "Yapısal ve termal analizler için güçlü bir mühendislik simülasyon yazılımı."
            },
            "QucsStudio": {
                "url": "http://qucsstudio.de/",
                "description": "Elektronik devre simülasyonu ve tasarımı için ücretsiz bir yazılım."
            },
            "FEA Tool": {
                "url": "https://www.featool.com/",
                "description": "Mühendislik alanında sonlu elemanlar analizi (FEA) ve simülasyonlar için kullanılan bir araç."
            },
            "Simulink": {
                "url": "https://www.mathworks.com/products/simulink.html",
                "description": "MATLAB tabanlı bir platform, dinamik sistemlerin modellemesi ve simülasyonu için kullanılır."
            },
            "Gmsh": {
                "url": "http://gmsh.info/",
                "description": "3D sonlu elemanlar ağları (mesh) oluşturmak için kullanılan açık kaynaklı bir yazılım."
            },
            "Elmer FEM": {
                "url": "https://www.csc.fi/web/elmer",
                "description": "Çoklu fizik analizleri için açık kaynaklı bir sonlu elemanlar (FEM) yazılımı."
            },
            "OpenFOAM": {
                "url": "https://www.openfoam.com/",
                "description": "Hesaplamalı akışkanlar dinamiği (CFD) analizleri için açık kaynaklı bir yazılım."
            },
            "Code_Aster": {
                "url": "https://www.code-aster.org/spip.php?rubrique2",
                "description": "Yapısal ve termal analizler için açık kaynaklı sonlu elemanlar yazılımı."
            },
            "Fusion 360 Electronics": {
                "url": "https://www.autodesk.com/products/fusion-360/overview",
                "description": "Elektronik devre tasarımı, PCB yerleşimi ve simülasyonu için Fusion 360'ın elektronik modülü."
            },
            "SimScale Public Projects": {
                "url": "https://www.simscale.com/projects/",
                "description": "SimScale'deki kamuya açık mühendislik projeleri, analizler ve simülasyonlar."
            },
            "OptiStruct": {
                "url": "https://www.altair.com/optistruct/",
                "description": "Yapısal optimizasyon ve analiz için kullanılan mühendislik yazılımı."
            },
            "Zuken": {
                "url": "https://www.zuken.com/",
                "description": "PCB ve kablo tasarımı için elektronik mühendislik çözümleri sunan yazılım platformu."
            },
            "HyperWorks": {
                "url": "https://altairhyperworks.com/",
                "description": "Ürün geliştirme ve optimizasyon için çoklu fizik simülasyonları sunan yazılım."
            },
            "AutoCAD Electrical": {
                "url": "https://www.autodesk.com/products/autocad/included-toolsets/autocad-electrical",
                "description": "Elektrik mühendisliği projeleri için özelleştirilmiş AutoCAD versiyonu."
            },
            "CircuitMaker": {
                "url": "https://circuitmaker.com/",
                "description": "Topluluk tabanlı PCB tasarım aracı, Altium'un ücretsiz sürümü."
            },
            "Simcenter": {
                "url": "https://www.plm.automation.siemens.com/global/en/products/simcenter/",
                "description": "Çoklu fizik simülasyonları ve test çözümleri sunan Siemens platformu."
            },
            "PSpice": {
                "url": "https://www.pspice.com/",
                "description": "Elektronik devrelerin simülasyonu ve doğrulanması için kullanılan popüler bir yazılım."
            },
            "GeoSlope": {
                "url": "https://www.geoslope.com/",
                "description": "Geoteknik mühendisliği projelerinde zemin stabilitesi ve akış analizleri için kullanılan bir yazılım."
            },
            "ETABS": {
                "url": "https://www.csiamerica.com/products/etabs",
                "description": "İnşaat mühendisliği projelerinde bina analizi ve tasarımı için kullanılan güçlü bir yazılım."
            },
            "MicroStation": {
                "url": "https://www.bentley.com/en/products/brands/microstation",
                "description": "Mühendislik ve mimarlık projelerinde kullanılan CAD tasarım yazılımı."
            },
            "SAP2000": {
                "url": "https://www.csiamerica.com/products/sap2000",
                "description": "İnşaat mühendisliği projeleri için genel yapı analiz ve tasarım yazılımı."
            },
            "LabVIEW": {
                "url": "https://www.ni.com/en-us/shop/labview.html",
                "description": "Mühendislik projelerinde veri toplama ve kontrol sistemleri için kullanılan grafik programlama dili."
            },
            "Scilab": {
                "url": "https://www.scilab.org/",
                "description": "Mühendislik ve bilimsel hesaplamalar için açık kaynaklı bir yazılım."
            },
            "OpenSees": {
                "url": "https://opensees.berkeley.edu/",
                "description": "İnşaat mühendisliği projelerinde yapısal ve geoteknik analizler için kullanılan açık kaynaklı yazılım."
            },
            "Alibre Design": {
                "url": "https://www.alibre.com/",
                "description": "3D CAD modelleme için kullanıcı dostu bir mühendislik tasarım yazılımı."
            },
            "Xcos": {
                "url": "https://www.scilab.org/software/xcos",
                "description": "Scilab ile entegre çalışan dinamik sistem simülasyon yazılımı."
            },
            "Flowcode": {
                "url": "https://www.flowcode.co.uk/",
                "description": "Mikrodenetleyiciler, robotik ve elektronik sistemlerin programlanması için kullanılan grafik programlama yazılımı."
            },
            "COMSOL Server": {
                "url": "https://www.comsol.com/comsol-server",
                "description": "COMSOL simülasyonlarının paylaşımı ve yönetimi için bulut tabanlı bir çözüm."
            },
            "STAAD.Pro": {
                "url": "https://www.bentley.com/en/products/brands/staad",
                "description": "İnşaat mühendisleri için yapı tasarımı ve analiz yazılımı."
            },
            "Multiphysics Object-Oriented Simulation Environment (MOOSE)": {
                "url": "https://mooseframework.org/",
                "description": "Çoklu fizik simülasyonları için açık kaynaklı sonlu elemanlar yazılımı."
            },
            "Ansys Fluent": {
                "url": "https://www.ansys.com/products/fluids/ansys-fluent",
                "description": "Hesaplamalı akışkanlar dinamiği (CFD) simülasyonları için kullanılan profesyonel bir yazılım."
            }
        },
        "Matematiksel Araçlar": {
            "Symbolab - Laplace Transform": {
                "url": "https://www.symbolab.com/solver/laplace-transform-calculator",
                "description": "Laplace dönüşümleri ve diğer matematiksel çözümler sunan araç."
            },
            "WolframAlpha": {
                "url": "https://www.wolframalpha.com/",
                "description": "Bilimsel ve matematiksel sorulara cevap veren güçlü bir hesaplama motoru."
            },
            "Matrix Calculator": {
                "url": "https://matrixcalc.org/tr/slu.html",
                "description": "Matris işlemleri ve denklemleri çözmek için kullanılan bir hesap makinesi."
            },
            "MathDF": {
                "url": "https://mathdf.com/dif/tr/",
                "description": "Matematiksel işlemler için türev, integral ve limit çözümleri sunan araç."
            },
            "dCode": {
                "url": "https://www.dcode.fr/lagrange-interpolating-polynomial",
                "description": "Lagrange interpolasyonu ve diğer matematiksel algoritmalar için kullanılan online platform."
            },
            "AtoZmath": {
                "url": "https://atozmath.com/CONM/NumeInterPola.aspx?q=LI&q1=1%60230.78%2c280.67%2c480.14%2c632.12%2c1020.45%2c1290.67%605%2c6.78%2c12.339%2c15.789%2c29.66%2c35.176%23%60255.72500000000002%60LI%602&dp=4&do=1",
                "description": "Numerik çözümler ve interpolasyon gibi matematiksel işlemleri gerçekleştiren bir platform."
            },
            "Planetcalc": {
                "url": "https://planetcalc.com/8680/",
                "description": "Matematiksel hesaplamalar ve çeşitli mühendislik hesaplamaları sunan bir araç."
            },
            "Desmos": {
                "url": "https://www.desmos.com/calculator",
                "description": "Online grafik hesap makinesi, özellikle fonksiyonların grafiğini çizmek için kullanılır."
            },
            "GeoGebra": {
                "url": "https://www.geogebra.org/",
                "description": "Dinamik matematik yazılımı, geometri, cebir ve kalkülüs gibi matematiksel işlemleri görselleştirir."
            },
            "Integral Calculator": {
                "url": "https://www.integral-calculator.com/",
                "description": "İntegral hesaplamaları yapmanıza yardımcı olan online bir araç."
            },
            "SymPy Gamma": {
                "url": "https://gamma.sympy.org/",
                "description": "Python tabanlı bir matematiksel hesaplama aracı, cebirsel işlemleri çözer."
            },
            "Mathway": {
                "url": "https://www.mathway.com/",
                "description": "Cebir, geometri, kalkülüs ve daha fazlası için çeşitli matematik problemlerini çözen bir platform."
            },
            "NumPy": {
                "url": "https://numpy.org/",
                "description": "Python tabanlı bilimsel hesaplamalar için kullanılan popüler bir kütüphane."
            },
            "Maple Calculator": {
                "url": "https://www.maplesoft.com/products/MapleCalculator/",
                "description": "Matematiksel hesaplamalar ve çözümlemeler için kullanılan güçlü bir araç."
            },
            "Calculatored": {
                "url": "https://www.calculatored.com/",
                "description": "Matematiksel hesaplamalar, finansal hesaplamalar ve mühendislik hesaplamaları için geniş bir hesap makinesi yelpazesi sunan platform."
            },
            "RedCrab Calculator": {
                "url": "https://redcrab-software.com/",
                "description": "Bilimsel ve mühendislik hesaplamaları yapabileceğiniz bir masaüstü uygulaması."
            },
            "SpeedCrunch": {
                "url": "https://www.speedcrunch.org/",
                "description": "Gelişmiş bir açık kaynaklı bilimsel hesap makinesi yazılımı."
            },
            "WIRIS": {
                "url": "https://www.wiris.com/en/solutions/calculator",
                "description": "Matematiksel hesaplamalar ve online çözümlemeler için kullanılan profesyonel bir platform."
            },
            "Meta Calculator": {
                "url": "https://www.meta-calculator.com/",
                "description": "Cebirsel, trigonometrik ve istatistiksel hesaplamalar yapabileceğiniz bir online hesap makinesi."
            },
            "Mathpapa": {
                "url": "https://www.mathpapa.com/",
                "description": "Cebir problemlerini çözmeye odaklanmış bir online matematik aracı."
            },
            "Quadratic Formula Calculator": {
                "url": "https://www.quadraticformulacalculator.net/",
                "description": "İkinci dereceden denklemleri çözmek için basit ve etkili bir hesap makinesi."
            }
        },
        "Teknoloji": {
            "ShiftDelete": {
                "url": "https://shiftdelete.net",
                "description": "Teknoloji haberleri, incelemeler ve güncel gelişmeler sunan popüler bir Türk teknoloji platformu."
            },
            "Webtekno": {
                "url": "https://www.webtekno.com",
                "description": "Teknoloji haberleri, ürün incelemeleri ve popüler bilim konularına odaklanan bir site."
            },
            "Webrazzi": {
                "url": "https://webrazzi.com",
                "description": "Türkiye'nin önde gelen internet ve teknoloji bloglarından biri, girişimcilik ve teknoloji dünyasını ele alır."
            },
            "Medium": {
                "url": "https://medium.com",
                "description": "Teknoloji, yazılım geliştirme, iş dünyası ve daha birçok konuda kullanıcılar tarafından oluşturulan makaleler içerir."
            },
            "Full Programlar İndir": {
                "url": "https://www.fullprogramlarindir.net",
                "description": "Farklı yazılım ve programların paylaşıldığı, indirme hizmeti sunan bir platform."
            },
            "Technopat Sosyal": {
                "url": "https://www.technopat.net/sosyal/",
                "description": "Teknoloji ve bilgisayar konularında kullanıcılar arasında bilgi paylaşımı yapılabilen bir forum platformu."
            },
            "The Hidden Wiki": {
                "url": "https://thehiddenwiki.org",
                "description": "Deep web ve dark web'deki kaynaklara erişim sağlayan bir rehber platformu."
            },
            "Wired": {
                "url": "https://www.wired.com/",
                "description": "Teknoloji ve bilim dünyasındaki yenilikleri ve gelişmeleri derinlemesine inceleyen uluslararası bir yayın."
            },
            "TechCrunch": {
                "url": "https://techcrunch.com/",
                "description": "Startuplar, teknoloji dünyası ve iş dünyasına dair güncel haberler ve analizler sunan global bir teknoloji platformu."
            },
            "Gizmodo": {
                "url": "https://gizmodo.com/",
                "description": "Teknoloji, bilim, popüler kültür ve eğlence dünyasına dair haberler ve yorumlar sunan bir blog."
            },
            "Ars Technica": {
                "url": "https://arstechnica.com/",
                "description": "Bilim, teknoloji, bilgi güvenliği ve bilgisayar donanımları üzerine detaylı incelemeler ve analizler sunan bir site."
            },
            "Engadget": {
                "url": "https://www.engadget.com/",
                "description": "Yeni teknoloji ürünleri ve gelişmeler hakkında incelemeler sunan popüler bir teknoloji haber sitesi."
            },
            "Hacker News": {
                "url": "https://news.ycombinator.com/",
                "description": "Teknoloji dünyasında yazılım geliştirme, startuplar ve inovasyonlarla ilgili topluluk odaklı haberler ve tartışmalar."
            },
            "CNET": {
                "url": "https://www.cnet.com/",
                "description": "Teknoloji haberleri, incelemeler ve ürün karşılaştırmaları sunan global bir teknoloji sitesi."
            },
            "Tom's Hardware": {
                "url": "https://www.tomshardware.com/",
                "description": "Bilgisayar donanımları, teknoloji incelemeleri ve rehberler sunan popüler bir platform."
            },
            "ZDNet": {
                "url": "https://www.zdnet.com/",
                "description": "İş dünyası ve teknoloji kesişiminde yer alan haberler, analizler ve rehberler sunan site."
            },
            "How-To Geek": {
                "url": "https://www.howtogeek.com/",
                "description": "Teknoloji dünyasında rehberler, ipuçları ve teknik çözümler sunan site."
            },
            "AnandTech": {
                "url": "https://www.anandtech.com/",
                "description": "Bilgisayar donanımları, mobil cihazlar ve teknoloji ürünleri hakkında derinlemesine incelemeler ve analizler sunan platform."
            },
            "Digital Trends": {
                "url": "https://www.digitaltrends.com/",
                "description": "Tüketici elektroniği, yeni teknolojiler ve yaşam tarzı üzerine haberler ve ürün incelemeleri sunar."
            },
            "The Verge": {
                "url": "https://www.theverge.com/",
                "description": "Teknoloji, bilim, sanat ve kültür alanındaki yenilikler ve gelişmeler hakkında içerik sunan popüler bir site."
            },
            "Slashdot": {
                "url": "https://slashdot.org/",
                "description": "Bilgisayar, teknoloji ve yazılım dünyasıyla ilgili haberler, incelemeler ve kullanıcı tartışmaları sunan bir platform."
            },
            "PCMag": {
                "url": "https://www.pcmag.com/",
                "description": "Bilgisayarlar, yazılımlar, donanımlar ve elektronik cihazlar hakkında incelemeler ve karşılaştırmalar sunan bir platform."
            },
            "MakeUseOf (MUO)": {
                "url": "https://www.makeuseof.com/",
                "description": "Teknolojik ürünler, yazılımlar ve dijital araçlar hakkında rehberler, ipuçları ve haberler sunan bir site."
            },
            "TechRadar": {
                "url": "https://www.techradar.com/",
                "description": "Teknoloji ürünleri, akıllı telefonlar, bilgisayarlar ve diğer cihazlar hakkında güncel haberler ve incelemeler sunan platform."
            },
            "T3": {
                "url": "https://www.t3.com/",
                "description": "En yeni teknoloji ürünleri, cihazlar ve yenilikler hakkında haberler ve rehberler sunan bir site."
            },
            "VentureBeat": {
                "url": "https://venturebeat.com/",
                "description": "Teknoloji ve startuplar dünyasındaki gelişmeleri ve analizleri kapsayan bir platform."
            },
            "Neowin": {
                "url": "https://www.neowin.net/",
                "description": "Windows, Microsoft ve diğer teknoloji devleri hakkında güncel haberler ve incelemeler sunan bir site."
            },
            "TechSpot": {
                "url": "https://www.techspot.com/",
                "description": "Bilgisayar donanımı, oyunlar ve yazılımlar hakkında güncel haberler ve rehberler sunan bir teknoloji platformu."
            }
        },
        "Görsel Araçlar": {
            "Luma Labs AI": {
                "url": "https://lumalabs.ai",
                "description": "Gerçekçi 3D modeller oluşturmak için kullanılan yapay zeka destekli platform."
            },
            "RunwayML": {
                "url": "https://app.runwayml.com/login",
                "description": "AI destekli video ve görüntü düzenleme araçları sunan popüler bir platform."
            },
            "MiniMaxi": {
                "url": "https://www.minimaxi.com",
                "description": "Görüntüleri optimize eden ve boyutlandıran bir araç."
            },
            "Kling AI": {
                "url": "https://www.klingai.com",
                "description": "Görüntü işleme ve yapay zeka destekli içerik oluşturma platformu."
            },
            "DeepFake VFX": {
                "url": "https://www.deepfakevfx.com",
                "description": "Yapay zeka kullanarak sahte videolar ve görseller oluşturan bir platform."
            },
            "Watermark Remover": {
                "url": "https://www.watermarkremover.io/tr",
                "description": "Görsellerdeki filigranları kolayca kaldırmanıza olanak sağlayan araç."
            },
            "BG Bye": {
                "url": "https://bgbye.fyrean.com",
                "description": "Görsellerin arka planını temizlemenize olanak tanıyan çevrimiçi araç."
            },
            "SAM2": {
                "url": "https://sam2.metademolab.com",
                "description": "Metin ve görüntüleri analiz eden bir yapay zeka uygulaması."
            },
            "Flux AI": {
                "url": "https://flux1.ai",
                "description": "Yapay zeka ile karmaşık dijital tasarımlar ve modeller oluşturmanıza olanak tanıyan platform."
            },
            "RenderNet AI": {
                "url": "https://rendernet.ai",
                "description": "AI destekli yüksek kaliteli render hizmetleri sunan bir platform."
            },
            "Picktochart": {
                "url": "https://create.piktochart.com/teams/32430246/dashboard",
                "description": "Grafik, infografik ve rapor oluşturmanıza yardımcı olan görsel araç platformu."
            },
            "Design AI": {
                "url": "https://designs.ai/designmaker/start",
                "description": "Tasarımlarınızı otomatikleştiren ve optimize eden yapay zeka destekli bir platform."
            },
            "Ideogram AI": {
                "url": "https://ideogram.ai/t/trending",
                "description": "Yapay zeka kullanarak görsel ve tipografik tasarımlar oluşturmanıza yardımcı olan bir araç."
            },
            "Replicate - Real ESRGAN": {
                "url": "https://replicate.com/nightmareai/real-esrgan",
                "description": "Görüntü çözünürlüğünü artırmak için kullanılan yapay zeka tabanlı bir araç."
            },
            "Canva Pro": {
                "url": "https://www.canva.com/pro/",
                "description": "Profesyonel grafik ve içerik tasarımı yapmanıza olanak sağlayan çevrimiçi platform."
            },
            "Leonardo AI": {
                "url": "https://app.leonardo.ai/auth/login?callbackUrl=%2F",
                "description": "Yapay zeka destekli sanat ve tasarım platformu."
            },
            "CapCut": {
                "url": "https://www.capcut.com/tools/ai-video-upscaler",
                "description": "AI destekli video düzenleme ve çözünürlüğü artırma aracı."
            },
            "Microsoft Designer": {
                "url": "https://designer.microsoft.com",
                "description": "Görsel tasarımlar ve içerik oluşturma için Microsoft’un yapay zeka destekli aracı."
            },
            "Vizard AI": {
                "url": "https://vizard.ai/editor?id=6295418",
                "description": "Yapay zeka destekli video düzenleme ve içerik oluşturma platformu."
            },
            "Bing Image Creator": {
                "url": "https://www.bing.com/images/create?",
                "description": "Yapay zeka ile metinleri görsellere dönüştüren Microsoft’un görsel oluşturma aracı."
            },
            "Veed": {
                "url": "https://www.veed.io/edit/0d9caceb-6003-4e0b-aacc-3125f6835173/media",
                "description": "Online video düzenleme ve montajlama için kullanabileceğiniz bir platform."
            },
            "Heygen": {
                "url": "https://www.heygen.com",
                "description": "AI destekli video oluşturma ve düzenleme platformu."
            },
            "LogoMakerr": {
                "url": "https://logomakerr.ai/?coupon=DropYourAi",
                "description": "Yapay zeka ile logo tasarımı yapmanıza olanak tanıyan araç."
            },
            "Brandmark": {
                "url": "https://app.brandmark.io/v3/",
                "description": "AI destekli logo ve marka kimliği tasarımı yapan platform."
            },
            "Hotpot AI": {
                "url": "https://hotpot.ai",
                "description": "Görsel düzenleme, grafik tasarım ve yapay zeka destekli içerik üretme platformu."
            },
            "PicsArt": {
                "url": "https://picsart.com/create/editor?category=miniapps&projectId=64f1ac574edec50011a8289a",
                "description": "Görsel düzenleme ve fotoğraf montajlama için kullanılan bir platform."
            },
            "Shutterstock": {
                "url": "https://www.shutterstock.com/tr/search/puzzle?image_type=generated",
                "description": "Yüksek kaliteli stok fotoğraflar ve AI tarafından oluşturulan görseller sunan bir platform."
            },
            "NightCafe": {
                "url": "https://creator.nightcafe.studio/?code=UNITEAI",
                "description": "Yapay zeka ile sanat ve görsel içerik üretme platformu."
            },
            "Giphy": {
                "url": "https://giphy.com/explore/ne-demek",
                "description": "GIF ve kısa animasyonlar için popüler bir platform."
            },
            "OpenAI DALL-E 2": {
                "url": "https://openai.com/index/dall-e-2/",
                "description": "OpenAI'ın metin tabanlı görsel oluşturma aracı."
            },
            "Stockimg AI": {
                "url": "https://stockimg.ai",
                "description": "Yapay zeka destekli yüksek kaliteli stok görseller oluşturma platformu."
            },
            "Pixlr Background Remover": {
                "url": "https://pixlr.com/tr/remove-background/",
                "description": "Görsellerin arka planını kaldırmanıza olanak sağlayan çevrimiçi araç."
            },
            "Online Video Cutter": {
                "url": "https://online-video-cutter.com/tr/crop-video",
                "description": "Videolarınızı kırpmanıza ve düzenlemenize olanak tanıyan çevrimiçi araç."
            },
            "LetsEnhance": {
                "url": "https://letsenhance.io/login",
                "description": "Yapay zeka ile görüntü çözünürlüğünü artırmanıza olanak tanıyan bir platform."
            },
            "PicsArt Object Remover": {
                "url": "https://picsart.com/tr/remove-object-from-photo/",
                "description": "Görsellerden nesne kaldırma işlemini yapay zeka ile gerçekleştiren bir araç."
            },
            "Elavra": {
                "url": "https://elavra.com",
                "description": "Görsel düzenleme ve içerik oluşturma için AI destekli bir platform."
            },
            "Vision Morpher": {
                "url": "https://visionmorpher.com",
                "description": "Yapay zeka ile görsel içerikleri dönüştürmenize olanak tanıyan platform."
            },
            "Lama Cleaner": {
                "url": "https://lama-cleaner-docs.vercel.app/install/try_online",
                "description": "Görsellerin detaylarını temizlemek ve iyileştirmek için kullanılan bir yapay zeka aracı."
            },
            "Remove.bg": {
                "url": "https://www.remove.bg",
                "description": "Görsellerdeki arka planları hızlıca kaldırmanıza olanak tanıyan bir araç."
            },
            "Immersity": {
                "url": "https://auth.immersity.ai/auth/realms/immersity/protocol/openid-connect/auth?client_id=leiapix-converter.leiapix.com&redirect_uri=https%3A%2F%2Fapp.immersity.ai%2Fupload&response_type=code&scope=openid&state=48d23b0bf4da4c50ab0b0b3a404d90b3&code_challenge=4XMWnuKBQi4wAquWla_H5YUZ4MSdmEx7v2-kEASRZEs&code_challenge_method=S256&response_mode=query",
                "description": "Yapay zeka tabanlı 3D görsel oluşturma ve geliştirme platformu."
            },
            "Cleanup Pictures": {
                "url": "https://cleanup.pictures",
                "description": "Görsellerdeki istenmeyen nesneleri kaldırmanıza olanak tanıyan bir çevrimiçi araç."
            },
            "Dragg AI": {
                "url": "https://dragganaitool.com/draggan-ai-install-on-mac-and-windows/",
                "description": "AI destekli görsel manipülasyon ve düzenleme aracı."
            },
            "Getimg AI": {
                "url": "https://getimg.ai/editor/proj-97pBkRH6uGNFWpImNKuiw",
                "description": "Yapay zeka ile görsel oluşturma ve düzenleme platformu."
            },
            "Craiyon": {
                "url": "https://www.craiyon.com/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "Yapay zeka ile metinden görüntü oluşturma aracı, eski adıyla DALL-E mini."
            },
            "Fotor": {
                "url": "https://www.fotor.com/",
                "description": "Fotoğraf düzenleme, grafik tasarım ve kolaj yapma için çevrimiçi bir platform."
            },
            "Photopea": {
                "url": "https://www.photopea.com/",
                "description": "Ücretsiz çevrimiçi fotoğraf düzenleme aracı, Photoshop ile benzer bir deneyim sunar."
            },
            "Remove.ai": {
                "url": "https://www.remove.ai/",
                "description": "Görsellerden hızlı ve kolay arka plan kaldırma işlemi için AI destekli bir araç."
            },
            "Deep Dream Generator": {
                "url": "https://deepdreamgenerator.com/",
                "description": "Yapay zeka ile sanat eserleri ve sürreal görseller oluşturmanıza olanak tanıyan platform."
            },
            "Artbreeder": {
                "url": "https://www.artbreeder.com/",
                "description": "Görsel içeriği birleştirerek yeni görseller oluşturmanıza olanak sağlayan AI destekli bir platform."
            },
            "BeFunky": {
                "url": "https://www.befunky.com/",
                "description": "Kolay ve hızlı fotoğraf düzenleme, kolaj yapma ve grafik tasarım için çevrimiçi bir araç."
            },
            "Clipping Magic": {
                "url": "https://clippingmagic.com/",
                "description": "Görüntülerin arka planlarını hızlıca kaldırmanıza olanak tanıyan çevrimiçi bir araç."
            },
            "Stencil": {
                "url": "https://getstencil.com/",
                "description": "Hızlı ve kolay sosyal medya görselleri oluşturmak için kullanılan bir grafik tasarım platformu."
            },
            "Piktochart": {
                "url": "https://piktochart.com/",
                "description": "İnfografikler, raporlar ve sunumlar oluşturmanıza olanak tanıyan çevrimiçi tasarım aracı."
            },
            "Visme": {
                "url": "https://www.visme.co/",
                "description": "Profesyonel görseller, sunumlar ve infografikler hazırlamak için çok yönlü bir tasarım platformu."
            },
            "Crello": {
                "url": "https://crello.com/",
                "description": "Canva benzeri bir grafik tasarım aracı, sosyal medya görselleri ve animasyonlar oluşturmanıza olanak tanır."
            },
            "Snappa": {
                "url": "https://snappa.com/",
                "description": "Kolay ve hızlı bir şekilde grafikler, sosyal medya görselleri ve afişler oluşturmanıza yardımcı olan araç."
            },
            "DesignBold": {
                "url": "https://www.designbold.com/",
                "description": "Grafik tasarım ve görsel oluşturma için kullanıcı dostu bir çevrimiçi platform."
            },
            "Gravit Designer": {
                "url": "https://www.designer.io/",
                "description": "Vektör tabanlı grafik tasarım aracı, hem amatörler hem de profesyoneller için uygundur."
            },
            "Vectr": {
                "url": "https://vectr.com/",
                "description": "Ücretsiz çevrimiçi vektör grafik tasarım aracı, basit arayüzü ile dikkat çeker."
            },
            "Krita": {
                "url": "https://krita.org/en/",
                "description": "Profesyonel dijital resim ve animasyon oluşturma aracı, özellikle sanatçılar için popülerdir."
            },
            "SVGator": {
                "url": "https://www.svgator.com/",
                "description": "SVG animasyonları oluşturmanıza olanak sağlayan bir çevrimiçi araç."
            },
            "Blender": {
                "url": "https://www.blender.org/",
                "description": "Ücretsiz ve açık kaynaklı 3D modelleme, animasyon ve görsel efektler oluşturma aracı."
            },
            "Inkscape": {
                "url": "https://inkscape.org/",
                "description": "Vektör tabanlı grafik ve illüstrasyonlar oluşturmak için kullanılan ücretsiz bir yazılım."
            },
            "GIMP": {
                "url": "https://www.gimp.org/",
                "description": "Ücretsiz ve açık kaynaklı fotoğraf düzenleme ve grafik tasarım programı, Photoshop'a alternatif olarak kullanılır."
            },
            "Pablo by Buffer": {
                "url": "https://pablo.buffer.com/",
                "description": "Sosyal medya görselleri oluşturmak için kullanılan ücretsiz ve basit bir araç."
            },
            "Adobe Spark": {
                "url": "https://spark.adobe.com/",
                "description": "Sosyal medya görselleri, videolar ve web sayfaları oluşturmanıza olanak tanıyan bir Adobe platformu."
            },
            "Figma": {
                "url": "https://www.figma.com/",
                "description": "UI/UX tasarımı ve prototipleme için kullanılan popüler bir bulut tabanlı tasarım aracı."
            },
            "Sketch": {
                "url": "https://www.sketch.com/",
                "description": "Web ve mobil uygulamalar için kullanıcı arayüzü ve kullanıcı deneyimi tasarımı yapmanıza olanak sağlayan bir araç."
            },
            "Vecteezy": {
                "url": "https://www.vecteezy.com/",
                "description": "Vektör grafikleri ve stok fotoğraflar sunan, kolay kullanımlı bir çevrimiçi platform."
            },
            "FotoJet": {
                "url": "https://www.fotojet.com/",
                "description": "Kolajlar, sosyal medya görselleri ve afişler oluşturmanıza yardımcı olan çevrimiçi grafik tasarım aracı."
            },
                "Easil": {
                "url": "https://about.easil.com/",
                "description": "Sosyal medya ve baskı materyalleri için profesyonel tasarımlar oluşturabileceğiniz bir grafik tasarım platformu."
            },
            "Animoto": {
                "url": "https://animoto.com/",
                "description": "Video ve slayt gösterileri oluşturmak için kullanılan bir video yapım aracı."
            },
            "Stencil": {
                "url": "https://getstencil.com/",
                "description": "Sosyal medya ve reklam kampanyaları için hızlıca görseller hazırlamanıza yardımcı olan çevrimiçi bir grafik tasarım aracı."
            },
            "Placeit": {
                "url": "https://placeit.net/",
                "description": "Mockup, tasarım ve video oluşturma platformu, özellikle marka tanıtımı için kullanılır."
            },
            "Emaze": {
                "url": "https://www.emaze.com/",
                "description": "Sunumlar, görsel hikaye anlatımı ve dijital içerikler oluşturmak için kullanılan bir platform."
            },
            "PosterMyWall": {
                "url": "https://www.postermywall.com/",
                "description": "Afiş, broşür ve sosyal medya grafiklerini kolayca oluşturabileceğiniz bir tasarım platformu."
            },
            "RelayThat": {
                "url": "https://relaythat.com/",
                "description": "Marka odaklı, tutarlı grafik tasarımlar oluşturmanıza olanak tanıyan bir platform."
            },
            "Snappa": {
                "url": "https://snappa.com/",
                "description": "Basit grafikler ve sosyal medya görselleri oluşturmanızı sağlayan çevrimiçi bir tasarım aracı."
            },
            "Lunacy": {
                "url": "https://icons8.com/lunacy",
                "description": "Ücretsiz vektör grafik tasarım aracı, özellikle UI/UX tasarımcıları için uygundur."
            },
            "Crello": {
                "url": "https://crello.com/",
                "description": "Grafik tasarım ve sosyal medya görselleri oluşturmak için kullanımı kolay bir araç."
            },
            "Vectr": {
                "url": "https://vectr.com/",
                "description": "Basit ve güçlü bir vektör grafik tasarım aracı, online veya masaüstü uygulama olarak kullanılabilir."
            },
            "Pixelied": {
                "url": "https://pixelied.com/",
                "description": "Kolayca sosyal medya, bloglar ve iş materyalleri için grafikler oluşturmanıza olanak tanıyan bir araç."
            },
            "Tyle": {
                "url": "https://tyle.io/",
                "description": "Otomatik olarak video ve görseller oluşturmanıza yardımcı olan bir yapay zeka tabanlı platform."
            },
            "Glorify": {
                "url": "https://glorify.com/",
                "description": "Sosyal medya ve e-ticaret mağazaları için grafik ve tasarımlar oluşturmanıza yardımcı olan bir tasarım platformu."
            },
            "DesignCap": {
                "url": "https://www.designcap.com/",
                "description": "Posterler, sunumlar ve infografikler oluşturmak için basit ve etkili bir araç."
            },
            "FotoFlexer": {
                "url": "https://fotoflexer.com/",
                "description": "Fotoğrafları düzenlemek ve kişiselleştirmek için kullanılan çevrimiçi bir düzenleme aracı."
            },
            "Fotor": {
                "url": "https://www.fotor.com/",
                "description": "Profesyonel seviyede fotoğraf düzenleme ve grafik tasarım imkanı sunan online bir platform."
            },
            "MockoFUN": {
                "url": "https://www.mockofun.com/",
                "description": "Mockup, afiş, sosyal medya grafik tasarımları oluşturmanıza olanak tanıyan bir grafik aracı."
            },
            "Photoroom": {
                "url": "https://www.photoroom.com/",
                "description": "Fotoğraflardan arka planı kaldırarak profesyonel görseller oluşturmanıza yardımcı olan bir araç."
            },
            "Stencil": {
                "url": "https://getstencil.com/",
                "description": "Sosyal medya ve reklam kampanyaları için hızlıca görseller hazırlamanıza yardımcı olan çevrimiçi bir grafik tasarım aracı."
            },
            "Biteable": {
                "url": "https://biteable.com/",
                "description": "Video içerikleri oluşturmak ve düzenlemek için kullanılan bir çevrimiçi araç."
            }
        },
        "Müzik ve Ses Araçları": {
            "SOUNDRAW": {
                "url": "https://soundraw.io/",
                "description": "Yapay zeka destekli müzik oluşturma aracı, kullanıcıların müzik tarzlarını kişiselleştirerek anında müzik üretmelerine olanak tanır."
            },
            "Krisp": {
                "url": "https://krisp.ai/",
                "description": "Gürültü engelleme teknolojisiyle arka plan seslerini kaldıran bir ses temizleme aracı."
            },
            "ElevenLabs": {
                "url": "https://elevenlabs.io/",
                "description": "Yapay zeka ile metinleri gerçekçi insan sesine dönüştüren ses sentezleme platformu."
            },
            "Murf AI": {
                "url": "https://murf.ai/",
                "description": "Profesyonel seslendirme ve ses sentezleme işlemleri için kullanılan AI tabanlı bir araç."
            },
            "AudioPen": {
                "url": "https://audiopen.ai/",
                "description": "Sesli notları yazıya çeviren ve fikirlerinizi hızlıca düzenleyen bir yapay zeka aracı."
            },
            "Mixkit": {
                "url": "https://mixkit.co/",
                "description": "Ücretsiz müzik, ses efektleri ve video klipleri sunan bir medya kütüphanesi."
            },
            "StampJam": {
                "url": "https://www.stampjam.com",
                "description": "Müzik üreticileri için çevrimiçi platform, kullanıcılara çeşitli araçlar ve içerikler sunar."
            },
            "Otter AI": {
                "url": "https://otter.ai/home",
                "description": "Sesli notları anında yazıya çeviren ve metin olarak düzenlemenizi sağlayan yapay zeka destekli bir transkripsiyon aracı."
            },
            "Adobe Podcast": {
                "url": "https://podcast.adobe.com/enhance",
                "description": "Adobe tarafından geliştirilen, podcast seslerini iyileştiren bir ses düzenleme aracı."
            },
            "Clipchamp AI Voice-Over Generator": {
                "url": "https://clipchamp.com/tr/features/ai-voice-over-generator/",
                "description": "Yapay zeka kullanarak seslendirme oluşturmanıza olanak tanıyan bir platform."
            },
            "Audiopen": {
                "url": "https://audiopen.ai/?authuser=0&prompt=consent&scope=email%20profile%20https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.profile%20https%3A%2F%2Fwww.googleapis.com%2Fauth%2Fuserinfo.email%20openid",
                "description": "Sesli düşüncelerinizi yazıya dökmenize olanak tanıyan bir sesli not aracı."
            },
            "Lyrical Labs": {
                "url": "https://lyricallabs.io/app",
                "description": "Şarkı sözleri ve müzikal içerik oluşturmanıza yardımcı olan AI tabanlı platform."
            },
            "Voiser": {
                "url": "https://voiser.net/hesabim/",
                "description": "Yapay zeka ile metinlerden insan sesi üreten bir seslendirme aracı."
            },
            "Designs AI": {
                "url": "https://designs.ai/designmaker/start",
                "description": "Çeşitli yaratıcı projeler için AI tabanlı içerik üretim araçları sunan bir platform."
            },
            "Medulus": {
                "url": "https://medulus.io",
                "description": "Ses ve müzik projeleri için AI destekli bir prodüksiyon platformu."
            },
            "Meshy AI": {
                "url": "https://www.meshy.ai/discover?via=jfhyrthf&gad_source=1&gclid=Cj0KCQjwurS3BhCGARIsADdUH53LMTNxQ94mQduubgda0qvScTw7StnCpoOmz7HXvM1Ic25_faokFLgaAufsEALw_wcB",
                "description": "Müzik prodüksiyonu ve ses tasarımı için yapay zeka destekli bir keşif ve üretim platformu."
            },
            "FakeYou": {
                "url": "https://fakeyou.com",
                "description": "Ünlülerin ve karakterlerin sesini kullanarak ses klipleri oluşturmanıza olanak tanıyan bir platform."
            },
            "AIVA": {
                "url": "https://www.aiva.ai/",
                "description": "Yapay zeka ile müzik besteleme ve düzenleme imkanı sunan bir platform."
            },
            "Soundtrap": {
                "url": "https://www.soundtrap.com/",
                "description": "Çevrimiçi müzik ve podcast düzenleme aracı, işbirliği yapma özellikleriyle öne çıkar."
            },
            "Landr": {
                "url": "https://www.landr.com/",
                "description": "Müzik mastering ve dağıtım hizmeti sunan, yapay zeka destekli ses işleme platformu."
            },
            "VocalRemover": {
                "url": "https://vocalremover.org/",
                "description": "Şarkılardan vokalleri ayırmanıza ve sadece enstrümantal veya karaoke versiyonlarını elde etmenize olanak tanır."
            },
            "Jamendo": {
                "url": "https://www.jamendo.com/start",
                "description": "Telifsiz müzik arşivine erişim sağlayan bir platform, hem dinleyici hem de içerik üreticileri için uygundur."
            },
            "Endlesss": {
                "url": "https://endlesss.fm/",
                "description": "Müzik prodüksiyonu için canlı, işbirliğine dayalı bir platform, kullanıcıların anında müzik oluşturmasına olanak tanır."
            },
            "Skoove": {
                "url": "https://www.skoove.com/",
                "description": "Yapay zeka destekli piyano öğrenme platformu, kişiselleştirilmiş dersler sunar."
            },
            "BandLab": {
                "url": "https://www.bandlab.com/",
                "description": "Müzik yaratma, düzenleme ve paylaşma imkanı sunan, ücretsiz bir dijital ses işleme (DAW) platformu."
            },
            "Audiotool": {
                "url": "https://www.audiotool.com/",
                "description": "Bulut tabanlı bir dijital müzik yapım platformu, çevrimiçi ses düzenleme ve prodüksiyon imkanı sunar."
            },
            "Noisli": {
                "url": "https://www.noisli.com/",
                "description": "Konsantrasyon ve rahatlama amacıyla özelleştirilebilir ses manzaraları sunan bir araç."
            }
        },
        "Veri Seti Siteleri": {
            "Kaggle": {
                "url": "https://www.kaggle.com/",
                "description": "Veri bilimi ve makine öğrenmesi projeleri için geniş bir veri seti arşivi sunan popüler platform."
            },
            "UCI Machine Learning Repository": {
                "url": "https://archive.ics.uci.edu/ml/index.php",
                "description": "Makine öğrenmesi projeleri için en eski ve en kapsamlı veri seti arşivlerinden biri."
            },
            "Google Dataset Search": {
                "url": "https://datasetsearch.research.google.com/",
                "description": "Google tarafından sunulan, dünyanın dört bir yanındaki veri setlerini keşfetmenize olanak tanıyan arama motoru."
            },
            "Data.gov": {
                "url": "https://www.data.gov/",
                "description": "Amerika Birleşik Devletleri hükümeti tarafından sunulan, farklı sektörlerden veri setlerine erişim sağlayan bir platform."
            },
            "AWS Open Data": {
                "url": "https://registry.opendata.aws/",
                "description": "Amazon Web Services tarafından sunulan, açık veri setlerine erişim sağlayan bir platform."
            },
            "Quandl": {
                "url": "https://www.quandl.com/",
                "description": "Finansal, ekonomik ve alternatif veri setlerine erişim sunan platform."
            },
            "World Bank Data": {
                "url": "https://data.worldbank.org/",
                "description": "Dünya Bankası tarafından sunulan, küresel kalkınma ve ekonomi ile ilgili veri setlerine erişim."
            },
            "DataHub": {
                "url": "https://datahub.io/",
                "description": "Farklı alanlardaki veri setlerini keşfetmenize olanak sağlayan açık veri platformu."
            },
            "FiveThirtyEight": {
                "url": "https://data.fivethirtyeight.com/",
                "description": "Gazetecilik ve araştırma amaçlı veri setlerine erişim sunan bir platform, politikadan spora geniş veri setleri sunar."
            },
            "Google Public Data Explorer": {
                "url": "https://www.google.com/publicdata/directory",
                "description": "Çeşitli kamuya açık veri kaynaklarına erişim sağlayan Google’ın veri keşif aracı."
            },
            "Open Data Soft": {
                "url": "https://www.opendatasoft.com/",
                "description": "Farklı alanlarda veri setleri sunan, açık veri platformu."
            },
            "data.world": {
                "url": "https://data.world/",
                "description": "Kullanıcıların veri setleri oluşturup paylaşabileceği, topluluk odaklı bir açık veri platformu."
            },
            "Figure Eight Datasets": {
                "url": "https://www.figure-eight.com/data-for-everyone/",
                "description": "Veri bilimi projeleri için kullanabileceğiniz çeşitli etiketlenmiş veri setleri sunan platform."
            },
            "UNData": {
                "url": "http://data.un.org/",
                "description": "Birleşmiş Milletler tarafından sağlanan küresel kalkınma, ekonomi, sağlık ve diğer alanlardaki veri setleri."
            },
            "European Union Open Data Portal": {
                "url": "https://data.europa.eu/euodp/en/home",
                "description": "Avrupa Birliği'nin çeşitli sektörlerden açık veri setlerine erişim sunan platformu."
            },
            "OpenML": {
                "url": "https://www.openml.org/",
                "description": "Makine öğrenmesi ve veri bilimi projeleri için açık veri setleri sağlayan topluluk tabanlı platform."
            },
            "Statista": {
                "url": "https://www.statista.com/",
                "description": "Pazar araştırması ve istatistiksel veri setlerine erişim sağlayan geniş bir platform."
            },
            "GitHub Datasets": {
                "url": "https://github.com/datasets",
                "description": "GitHub üzerinden farklı konularda topluluk tarafından paylaşılan açık veri setleri."
            },
            "Zenodo": {
                "url": "https://zenodo.org/",
                "description": "Akademik çalışmalar ve bilimsel araştırmalar için veri setleri ve kaynaklar sağlayan açık erişim platformu."
            },
            "DRYAD": {
                "url": "https://datadryad.org/stash",
                "description": "Bilimsel ve akademik araştırmalar için veri setlerine erişim sağlayan açık kaynaklı bir platform."
            },
            "Figshare": {
                "url": "https://figshare.com/",
                "description": "Akademik ve bilimsel verilerin paylaşımına olanak sağlayan açık veri platformu."
            },
            "Harvard Dataverse": {
                "url": "https://dataverse.harvard.edu/",
                "description": "Harvard Üniversitesi tarafından sunulan geniş veri seti arşivi, araştırmacılar tarafından paylaşılmış verileri içerir."
            },
            "KDnuggets Datasets": {
                "url": "https://www.kdnuggets.com/datasets/index.html",
                "description": "Veri bilimi, makine öğrenmesi ve büyük veri projeleri için çeşitli veri setlerine erişim sunan platform."
            },
            "ICPSR": {
                "url": "https://www.icpsr.umich.edu/web/pages/",
                "description": "Sosyal bilimler araştırmaları için veri setleri sunan bir araştırma veri arşivi."
            },
            "Public Tableau Datasets": {
                "url": "https://www.tableau.com/learn/articles/free-public-data-sets",
                "description": "Tableau ile kullanılabilecek ücretsiz ve halka açık veri setlerinin listelendiği platform."
            },
            "Yahoo Finance": {
                "url": "https://finance.yahoo.com/",
                "description": "Finansal veri setleri ve piyasa verileri sunan platform, özellikle ekonomik ve finansal analizler için kullanılır."
            },
            "Awesome Public Datasets": {
                "url": "https://github.com/awesomedata/awesome-public-datasets",
                "description": "GitHub üzerinde çeşitli alanlarda toplanmış geniş bir halka açık veri seti koleksiyonu."
            },
            "Pew Research Datasets": {
                "url": "https://www.pewresearch.org/download-datasets/",
                "description": "Sosyal, demografik ve politik araştırmalar için veri setleri sunan bir platform."
            },
            "DataFerrett": {
                "url": "https://dataferrett.census.gov/",
                "description": "ABD nüfus sayımı ve diğer sosyo-ekonomik verileri analiz etmek için kullanılan bir araç ve veri seti kaynağı."
            },
            "Re3data": {
                "url": "https://www.re3data.org/",
                "description": "Araştırma veri setleri için geniş bir küresel arşiv sunan bir açık erişim platformu."
            }
        },
        "Simülasyon ve Eğitim": {
            "Ludi": {
                "url": "https://www.ludi.one",
                "description": "Strateji ve iş yönetimi simülasyonları sunan bir platform."
            },
            "Wisdolia": {
                "url": "https://www.wisdolia.com/",
                "description": "Eğitim amaçlı, özellikle sınavlara hazırlık için kullanılan bir çalışma kartı platformu."
            },
            "Transkriptor": {
                "url": "https://www.transkriptor.com/",
                "description": "Ses dosyalarını yazıya döken bir transkripsiyon aracı, eğitim ve not alma amaçlı kullanılır."
            },
            "Formula Bot": {
                "url": "https://formulabot.com/",
                "description": "Matematiksel formülleri çözmek ve öğrenmek için kullanılan bir eğitim aracı."
            },
            "Sim Companies": {
                "url": "https://simcompanies.com/",
                "description": "İş dünyasına dair stratejik simülasyon oyunları sunan bir platform."
            },
            "MuscleWiki": {
                "url": "https://musclewiki.com/",
                "description": "Kas grupları üzerine egzersizler ve eğitimler sunan bir platform, fitness simülasyonu."
            },
            "GeoFS": {
                "url": "https://www.geo-fs.com",
                "description": "Uçuş simülasyonları sunan ücretsiz çevrimiçi bir platform."
            },
            "Slow Roads": {
                "url": "https://slowroads.io",
                "description": "Sürüş simülasyonları sunan, rahatlatıcı bir sürüş deneyimi sağlayan bir simülasyon oyunu."
            },
            "Outside Simulator": {
                "url": "https://outsidesimulator.com",
                "description": "Dış mekan ortamlarını simüle eden ve keşfetme imkanı sunan bir çevrimiçi platform."
            },
            "Classic Reload": {
                "url": "https://classicreload.com/#",
                "description": "Eski DOS ve retro oyunları simüle ederek oynayabileceğiniz bir platform."
            },
            "Play DOS Games": {
                "url": "https://www.playdosgames.com",
                "description": "Eski DOS oyunlarını çevrimiçi olarak oynayabileceğiniz bir oyun simülasyon platformu."
            },
            "PhET Interactive Simulations": {
                "url": "https://phet.colorado.edu/",
                "description": "Fizik, kimya, biyoloji ve matematik gibi bilim alanlarında interaktif simülasyonlar sunan bir eğitim platformu."
            },
            "Algodoo": {
                "url": "http://www.algodoo.com/",
                "description": "Fizik simülasyonları ile öğrenmeyi eğlenceli hale getiren bir platform."
            },
            "TeachEngineering": {
                "url": "https://www.teachengineering.org/",
                "description": "STEM eğitimi için çeşitli mühendislik aktiviteleri ve ders planları sunan bir eğitim kaynağı."
            },
            "Virtual Labs": {
                "url": "http://www.vlab.co.in/",
                "description": "Bilimsel deneyleri simüle eden ve öğrencilere sanal laboratuvar deneyimi sunan bir platform."
            },
            "The Physics Classroom": {
                "url": "https://www.physicsclassroom.com/",
                "description": "Fizik simülasyonları ve ders materyalleri sunan bir eğitim platformu."
            },
            "Code.org": {
                "url": "https://code.org/",
                "description": "Programlama ve bilgisayar bilimi eğitimi için interaktif dersler ve projeler sunan bir eğitim platformu."
            },
            "Zooniverse": {
                "url": "https://www.zooniverse.org/",
                "description": "Kullanıcıların bilimsel projelere katkıda bulunabileceği interaktif bir platform."
            },
            "FlightGear": {
                "url": "https://www.flightgear.org/",
                "description": "Gelişmiş uçuş simülasyonları sunan açık kaynaklı bir platform."
            },
            "Coursera Labs": {
                "url": "https://www.coursera.org/labs",
                "description": "Online kurslar sırasında uygulamalı laboratuvar deneyimleri sunan bir platform."
            },
            "Educreations": {
                "url": "https://www.educreations.com/",
                "description": "Öğretmenlerin ve öğrencilerin eğitim videoları oluşturmasına olanak tanıyan interaktif bir eğitim platformu."
            }
        },
        "Eğitim Yapay Zeka": {
            "QuizBot": {
                "url": "https://quizbot.ai",
                "description": "Yapay zeka ile testler ve sınav soruları oluşturmanıza olanak tanıyan bir platform."
            },
            "TestMake": {
                "url": "https://testmake.app/create",
                "description": "Kullanıcıların sınav ve quizler oluşturmasına yardımcı olan AI tabanlı bir araç."
            },
            "Smodin": {
                "url": "https://smodin.io/tr/omni",
                "description": "AI destekli çok amaçlı eğitim ve yazı araçları sunan bir platform."
            },
            "Opexams": {
                "url": "https://opexams.com/tr/free-questions-generator/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "Yapay zeka ile sınav soruları ve quizler oluşturan bir platform."
            },
            "MathGPT Pro": {
                "url": "https://mathgptpro.com/app/session?u=0",
                "description": "Matematik problemlerini çözen ve öğrenmenize yardımcı olan yapay zeka tabanlı bir araç."
            },
            "Quiz Wizard": {
                "url": "https://app.getquizwizard.com/auth/login",
                "description": "Sınav soruları ve quizler hazırlamanıza yardımcı olan yapay zeka destekli bir platform."
            },
            "Academic Earth": {
                "url": "https://academicearth.org",
                "description": "Dünyanın en iyi üniversitelerinden ücretsiz çevrimiçi derslere ve kurslara erişim sağlayan bir eğitim platformu."
            },
            "AlbertBro": {
                "url": "https://www.albertbro.com/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "Yapay zeka destekli sınav hazırlık ve eğitim aracı, öğrencilere kişiselleştirilmiş eğitim sağlar."
            },
            "Chegg": {
                "url": "https://www.chegg.com/study/qa",
                "description": "Çeşitli eğitim materyalleri ve çözümler sunan, öğrencilere yönelik bir platform."
            },
            "SSA Eğitim Programları": {
                "url": "https://www.ssa.gov.tr/egitim-programlari",
                "description": "Sosyal Güvenlik Kurumu tarafından sunulan çeşitli eğitim programları ve içerikleri."
            },
            "BTK Akademi": {
                "url": "https://www.btkakademi.gov.tr/portal",
                "description": "Bilgi Teknolojileri ve İletişim Kurumu tarafından sunulan online eğitimler ve sertifika programları."
            },
            "EdTech AI": {
                "url": "https://www.edtech.ai/",
                "description": "Eğitim teknolojileri alanında yapay zeka çözümleri sunan bir platform."
            },
            "Smarty AI": {
                "url": "https://www.smartyai.com/",
                "description": "Öğrenme süreçlerini optimize eden ve öğrencilere kişiselleştirilmiş rehberlik sunan bir yapay zeka aracı."
            },
            "Socratic by Google": {
                "url": "https://socratic.org/",
                "description": "Öğrencilerin matematik, bilim ve diğer derslerle ilgili sorularını çözmelerine yardımcı olan bir yapay zeka uygulaması."
            },
            "Century Tech": {
                "url": "https://www.century.tech/",
                "description": "Kişiselleştirilmiş öğrenme yolları sunan ve öğretmenlere veri analitiği sağlayan yapay zeka destekli bir eğitim platformu."
            },
            "Knewton": {
                "url": "https://www.knewton.com/",
                "description": "Öğrencilere kişiselleştirilmiş eğitim materyalleri sunan yapay zeka tabanlı adaptif öğrenme platformu."
            },
            "Querium": {
                "url": "https://www.querium.com/",
                "description": "STEM eğitiminde yapay zeka tabanlı rehberlik sunan bir platform."
            },
            "Yippity": {
                "url": "https://www.yippity.com/",
                "description": "Yapay zeka kullanarak hızlıca quizler ve sınavlar oluşturmanıza olanak tanıyan bir araç."
            },
            "Merlyn Mind": {
                "url": "https://www.merlyn.org/",
                "description": "Öğretmenlere sınıf yönetiminde yardımcı olan yapay zeka tabanlı bir asistan."
            },
            "Content Technologies Inc. (CTI)": {
                "url": "https://www.cti.ai/",
                "description": "Yapay zeka kullanarak eğitim materyalleri ve içerikler oluşturan bir platform."
            },
            "Gradescope": {
                "url": "https://www.gradescope.com/",
                "description": "Yapay zeka kullanarak sınavları ve ödevleri değerlendiren bir platform."
            },
            "Riiid Labs": {
                "url": "https://www.riiid.co/",
                "description": "Yapay zeka tabanlı kişiselleştirilmiş öğrenme çözümleri sunan bir platform."
            },
            "Squirrel AI": {
                "url": "http://www.squirrelai.com/",
                "description": "Yapay zeka ile kişiselleştirilmiş eğitim sağlayan bir adaptif öğrenme platformu."
            },
            "Knowji": {
                "url": "https://www.knowji.com/",
                "description": "Yapay zeka tabanlı sesli öğrenme aracı, özellikle dil öğrenimi için kullanılır."
            },
            "DreamBox Learning": {
                "url": "https://www.dreambox.com/",
                "description": "Yapay zeka destekli kişiselleştirilmiş matematik öğrenme platformu."
            },
            "Carnegie Learning": {
                "url": "https://www.carnegielearning.com/",
                "description": "Yapay zeka ile desteklenmiş matematik ve dil öğrenimi platformu."
            },
            "Cognii": {
                "url": "https://www.cognii.com/",
                "description": "Yapay zeka ile sanal öğrenme asistanı sunan eğitim platformu."
            },
            "Smart Sparrow": {
                "url": "https://www.smartsparrow.com/",
                "description": "Yapay zeka destekli kişiselleştirilmiş eğitim içeriği oluşturan bir platform."
            },
            "Bakpax": {
                "url": "https://www.bakpax.com/",
                "description": "Yapay zeka kullanarak sınavları anında değerlendiren ve geri bildirim sunan bir araç."
            },
            "TutorAI": {
                "url": "https://tutorai.me/",
                "description": "Yapay zeka destekli, öğrencilere kişiselleştirilmiş dersler ve rehberlik sağlayan bir platform."
            },
            "Third Space Learning": {
                "url": "https://thirdspacelearning.com/",
                "description": "Matematik eğitiminde yapay zeka kullanarak öğrenciler için kişiselleştirilmiş dersler sunan bir platform."
            },
            "Sana Labs": {
                "url": "https://sanalabs.com/",
                "description": "Yapay zeka tabanlı eğitim teknolojisiyle kişiselleştirilmiş öğrenme ve bilgi yönetimi çözümleri sunan bir platform."
            },
            "Scribo AI": {
                "url": "https://www.literatu.com/scribo-ai",
                "description": "Yazılı metinlerde dil bilgisi ve içerik analizleri sunarak öğrencilere rehberlik eden yapay zeka aracı."
            },
            "ReadyAI": {
                "url": "https://www.readyai.org/",
                "description": "Çocuklara yapay zeka kavramlarını öğretmek için hazırlanmış bir eğitim platformu."
            },
            "Brainly": {
                "url": "https://brainly.com/",
                "description": "Öğrencilerin sorularını yanıtlayan ve çözüm önerileri sunan yapay zeka destekli eğitim platformu."
            },
            "Jellynote": {
                "url": "https://www.jellynote.com/",
                "description": "Yapay zeka destekli müzik öğrenme platformu, nota ve çalma teknikleri öğretir."
            },
            "Mathway": {
                "url": "https://www.mathway.com/",
                "description": "Matematik problemlerini çözen ve adım adım açıklamalar sunan bir yapay zeka aracı."
            }
        },
        "Akademik": {
            "Enerdata Yearbook": {
                "url": "https://yearbook.enerdata.net",
                "description": "Küresel enerji piyasaları ve enerji politikaları hakkında kapsamlı veriler sunan bir kaynak."
            },
            "Global Energy Monitor": {
                "url": "https://globalenergymonitor.org/tr/",
                "description": "Dünya çapındaki enerji projeleri ve altyapıları hakkında bilgi sağlayan bir veri platformu."
            },
            "PDF Drive": {
                "url": "https://www.pdfdrive.com",
                "description": "Ücretsiz akademik kitap ve dokümanların paylaşıldığı geniş bir arşiv."
            },
            "World Bank": {
                "url": "https://www.worldbank.org/en/home",
                "description": "Dünya Bankası tarafından sunulan küresel ekonomik ve sosyal kalkınma verileri."
            },
            "Academia": {
                "url": "https://www.academia.edu/search?q=Teknoloji+ve+Toplum",
                "description": "Akademisyenlerin ve araştırmacıların çalışmalarını paylaştığı bir platform."
            },
            "Semantic Scholar": {
                "url": "https://www.semanticscholar.org/search?q=Teknoloji%20ve%20Toplum&sort=relevance",
                "description": "Yapay zeka destekli akademik araştırma platformu, makaleler ve çalışmalar arasında hızlı arama yapmanızı sağlar."
            },
            "Our World in Data": {
                "url": "https://ourworldindata.org",
                "description": "Küresel sosyal, ekonomik ve çevresel verileri analiz eden, grafiklerle sunan bir platform."
            },
            "Trading Economics": {
                "url": "https://tradingeconomics.com/italy/research-and-development-expenditure-percent-of-gdp-wb-data.html",
                "description": "Küresel ekonomik veriler ve göstergeler sunan bir finansal veri platformu."
            },
            "Sci-Hub": {
                "url": "https://sci-hub.se",
                "description": "Bilimsel makalelere ücretsiz erişim sağlayan, araştırmacılara yönelik bir platform."
            },
            "IEEE": {
                "url": "https://www.ieee.org",
                "description": "Elektrik ve elektronik mühendisliği alanındaki en önemli akademik çalışmalar ve standartların yer aldığı bir platform."
            },
            "Scholar Commons": {
                "url": "https://scholarcommons.sc.edu",
                "description": "Akademik çalışmalar ve tezlerin paylaşıldığı açık erişimli bir platform."
            },
            "Stanford University Libraries": {
                "url": "https://library.stanford.edu",
                "description": "Stanford Üniversitesi'nin akademik kaynaklarına erişim sağlayan bir platform."
            },
            "British Library": {
                "url": "https://www.bl.uk/Home.do;jsessionid=FFB93098C511833EEBBAD37BCAAD2674",
                "description": "İngiliz Kütüphanesi'nden akademik ve tarihi kaynaklar."
            },
            "ResearchGate": {
                "url": "https://www.researchgate.net",
                "description": "Akademisyenlerin araştırma paylaştığı ve iş birliği yaptığı bir platform."
            },
            "Asos Index": {
                "url": "https://asosindex.com.tr",
                "description": "Türkiye merkezli akademik makaleleri indeksleyen bir veri tabanı."
            },
            "ProQuest": {
                "url": "https://www.proquest.com",
                "description": "Akademik tezler, makaleler ve veri setlerine erişim sağlayan bir platform."
            },
            "Scopus": {
                "url": "https://www.scopus.com/freelookup/form/author.uri",
                "description": "Dünyanın en büyük akademik makale ve atıf veri tabanlarından biri."
            },
            "The Open University": {
                "url": "https://www.open.ac.uk",
                "description": "Online eğitim ve açık kaynak materyaller sunan bir akademik platform."
            },
            "Makaleler (MKUT)": {
                "url": "https://makaleler.mkutup.gov.tr/Default.aspx",
                "description": "Türkiye'deki akademik makalelerin toplandığı bir veri tabanı."
            },
            "Toplu Katalog": {
                "url": "https://www.toplukatalog.gov.tr",
                "description": "Türkiye'deki kütüphanelerde bulunan kitap ve kaynakların toplu katalogu."
            },
            "Ulusal Tez Merkezi": {
                "url": "https://tez.yok.gov.tr/UlusalTezMerkezi/",
                "description": "Türkiye'deki akademik tezlere erişim sağlayan YÖK'e ait bir veri tabanı."
            },
            "Google Scholar": {
                "url": "https://scholar.google.com/schhp?hl=tr",
                "description": "Akademik makaleler ve tezler arasında arama yapmanızı sağlayan Google'ın akademik arama motoru."
            },
            "Library Genesis": {
                "url": "https://libgen.is",
                "description": "Bilimsel ve akademik kitaplara ücretsiz erişim sunan bir veri tabanı."
            },
            "TÜİK": {
                "url": "https://data.tuik.gov.tr",
                "description": "Türkiye İstatistik Kurumu'nun sosyal ve ekonomik verileri sunduğu resmi veri platformu."
            },
            "Trade Atlas": {
                "url": "https://www.tradeatlas.com/tr/global-ticaret-veritabani?gclid=Cj0KCQjw06OTBhC_ARIsAAU1yOW1DT-9G433YQcKtAUO-JFyewna0VTS-EEy5cq1TyOBcCibpM0yEg4aAjDLEALw_wcB",
                "description": "Uluslararası ticaret verileri sunan bir platform."
            },
            "Country Economy": {
                "url": "https://countryeconomy.com",
                "description": "Ülkeler hakkında ekonomik veriler ve istatistikler sunan bir platform."
            },
            "CBRT EVDS": {
                "url": "https://evds2.tcmb.gov.tr",
                "description": "Türkiye Cumhuriyet Merkez Bankası tarafından sunulan ekonomik veriler."
            },
            "Indeed Hiring": {
                "url": "https://www.indeed.com/hire?from=gnav-employerlogo-employer--post-press--employer-desktop",
                "description": "İşe alım ve kariyer verileri sunan bir platform."
            },
            "Macrotrends": {
                "url": "https://www.macrotrends.net",
                "description": "Uzun vadeli finansal ve ekonomik trendleri analiz eden bir platform."
            },
            "INSEE": {
                "url": "https://www.insee.fr/en/metadonnees/definition/c1425#:~:text=Exports%20of%20goods%20and%20services%20consist%20of%20transactions%20in%20goods,between%20residents%20and%20non-residents.",
                "description": "Fransa'daki resmi istatistikler ve ekonomik veriler sunan bir platform."
            },
            "Statista": {
                "url": "https://www.statista.com",
                "description": "Küresel pazar ve tüketici verileri sunan bir istatistik platformu."
            },
            "CEIC Data": {
                "url": "https://www.ceicdata.com/en",
                "description": "Uluslararası ekonomik göstergeler ve veri setlerine erişim sunan bir platform."
            },
            "Mark Inventa": {
                "url": "https://www.mark-inventa.com",
                "description": "Ticari marka verileri ve fikri mülkiyet ile ilgili bilgi sağlayan bir platform."
            },
            "OECD": {
                "url": "https://www.oecd.org",
                "description": "Ekonomik Kalkınma ve İşbirliği Örgütü'nün (OECD) sosyal ve ekonomik verilerini sunan bir platform."
            },
            "Lexology": {
                "url": "https://www.lexology.com",
                "description": "Hukuki makaleler, yorumlar ve analizler içeren bir bilgi platformu."
            },
            "Deris": {
                "url": "https://deris.com/privacy-policy",
                "description": "Fikri mülkiyet hukuku ve patentlerle ilgili veri ve hizmetler sunan bir platform."
            },
            "World Intellectual Property Organization (WIPO)": {
                "url": "https://www.wipo.int/portal/en/",
                "description": "Küresel fikri mülkiyet ve patent verileri sunan bir platform."
            },
            "CORE": {
                "url": "https://core.ac.uk/",
                "description": "Dünyanın dört bir yanındaki akademik açık erişim kaynaklarına erişim sağlayan bir platform."
            },
            "JSTOR": {
                "url": "https://www.jstor.org/",
                "description": "Tarih, sanat, sosyal bilimler gibi alanlarda akademik dergiler ve kitaplar sunan bir platform."
            },
            "Zenodo": {
                "url": "https://zenodo.org/",
                "description": "Bilimsel çalışmaları paylaşan ve arşivleyen açık erişim akademik veri platformu."
            },
            "OpenDOAR": {
                "url": "https://v2.sherpa.ac.uk/opendoar/",
                "description": "Dünya çapındaki akademik açık erişim arşivlerine erişim sağlayan bir dizin."
            },
            "DOAJ (Directory of Open Access Journals)": {
                "url": "https://www.doaj.org/",
                "description": "Açık erişimli akademik dergileri listeleyen ve indeksleyen bir platform."
            },
            "SSRN": {
                "url": "https://www.ssrn.com/",
                "description": "Sosyal bilimler, hukuk ve ekonomi alanlarında çalışma ve araştırma makaleleri sunan bir veri tabanı."
            },
            "EBSCOhost": {
                "url": "https://www.ebsco.com/",
                "description": "Çeşitli akademik dergi, makale ve kaynaklara erişim sağlayan bir dijital kütüphane."
            },
            "ERIC": {
                "url": "https://eric.ed.gov/",
                "description": "Eğitim araştırmalarına odaklanan ve akademik makaleler sunan bir veri tabanı."
            },
            "arXiv": {
                "url": "https://arxiv.org/",
                "description": "Fizik, matematik, bilgisayar bilimleri gibi alanlarda açık erişim akademik makalelere ev sahipliği yapan platform."
            },
            "PLOS One": {
                "url": "https://journals.plos.org/plosone/",
                "description": "Çeşitli bilim dallarında açık erişim akademik makaleler sunan bir dergi."
                
            }
        },
        "SQL ve Veri Bilimi": {
            "Text2SQL.AI": {
                "url": "https://text2sql.ai/",
                "description": "Doğal dil ifadelerini SQL sorgularına dönüştüren yapay zeka tabanlı araç."
            },
            "Microsoft Azure": {
                "url": "https://azure.microsoft.com/",
                "description": "Microsoft’un bulut platformu, veri bilimi, makine öğrenmesi ve SQL çözümleri sunar."
            },
            "Kaggle": {
                "url": "https://www.kaggle.com/",
                "description": "Veri bilimi projeleri için geniş veri setleri ve yarışmalar sunan popüler platform."
            },
            "Felvin": {
                "url": "https://felvin.com/",
                "description": "Veri bilimi ve otomasyon süreçleri için çeşitli yapay zeka araçları sunan bir platform."
            },
            "Zapier": {
                "url": "https://zapier.com/",
                "description": "Farklı web uygulamaları arasında otomatik veri entegrasyonu ve iş akışı sağlayan bir araç."
            },
            "SQLZoo": {
                "url": "https://sqlzoo.net/",
                "description": "SQL dilini öğrenmek ve SQL sorguları ile ilgili pratik yapmak için interaktif bir eğitim platformu."
            },
            "DataCamp": {
                "url": "https://www.datacamp.com/",
                "description": "Veri bilimi, makine öğrenmesi ve SQL gibi alanlarda interaktif eğitimler sunan çevrimiçi platform."
            },
            "Mode": {
                "url": "https://mode.com/sql-tutorial/",
                "description": "SQL ve veri analizi konusunda kapsamlı öğreticiler ve araçlar sunan bir platform."
            },
            "BigQuery": {
                "url": "https://cloud.google.com/bigquery",
                "description": "Google Cloud tarafından sunulan, büyük veri analitiği ve SQL sorguları için bulut tabanlı bir çözüm."
            },
            "SQLBolt": {
                "url": "https://sqlbolt.com/",
                "description": "SQL'i öğrenmek için etkileşimli dersler ve öğreticiler sunan bir platform."
            },
            "StrataScratch": {
                "url": "https://www.stratascratch.com/",
                "description": "Gerçek dünya SQL ve veri bilimi problemlerini çözmeye yönelik araçlar ve veri setleri sunan bir platform."
            },
            "DB Fiddle": {
                "url": "https://www.db-fiddle.com/",
                "description": "Farklı SQL sorgularını çevrimiçi olarak test edebileceğiniz bir platform."
            },
            "Codecademy SQL Course": {
                "url": "https://www.codecademy.com/learn/learn-sql",
                "description": "SQL öğrenmek isteyenler için kapsamlı dersler ve alıştırmalar sunan çevrimiçi eğitim platformu."
            }
        },
        "Yazılım": {
            "Chatbase": {
                "url": "https://chatbase.co/",
                "description": "Chatbot oluşturma ve analitik araçları sunan yapay zeka tabanlı bir platform."
            },
            "Replit": {
                "url": "https://replit.com",
                "description": "Çevrimiçi kodlama ve geliştirme platformu, çeşitli dillerde proje oluşturmanızı sağlar."
            },
            "Colab": {
                "url": "https://colab.research.google.com",
                "description": "Google tarafından sunulan, bulut tabanlı Python çalışma ortamı, özellikle makine öğrenmesi projeleri için kullanılır."
            },
            "Landing AI": {
                "url": "https://app.landing.ai/app/52203340914698/home",
                "description": "Yapay zeka çözümleri sunan, özellikle endüstriyel alanlara odaklanmış bir platform."
            },
            "Goblin Tools": {
                "url": "https://goblin.tools",
                "description": "Yapay zeka destekli iş akışlarını basitleştiren, zaman yönetimi ve organizasyon araçları sunan bir platform."
            },
            "VirusTotal": {
                "url": "https://www.virustotal.com/gui/home/upload",
                "description": "Dosya ve URL'leri kötü amaçlı yazılım taramasından geçiren bir çevrimiçi güvenlik platformu."
            },
            "Diagrams.net": {
                "url": "https://app.diagrams.net",
                "description": "Diyagramlar ve akış şemaları oluşturabileceğiniz ücretsiz bir çevrimiçi araç."
            },
            "Lucidchart": {
                "url": "https://lucid.app/users/login?referredProduct=lucidchart",
                "description": "İş akışları ve süreç diyagramları oluşturmaya yönelik, işbirliğine dayalı bir platform."
            },
            "BlackBox AI": {
                "url": "https://www.blackbox.ai",
                "description": "Kodlama süreçlerini hızlandıran ve geliştirme aşamalarında yardımcı olan yapay zeka tabanlı bir platform."
            },
            "Code2Flow": {
                "url": "https://code2flow.com",
                "description": "Akış şemaları ve süreç diyagramları oluşturmanıza yardımcı olan bir platform."
            },
            "GitHub": {
                "url": "https://github.com",
                "description": "Yazılım projelerini yönetmek ve paylaşmak için kullanılan dünyanın en büyük açık kaynak kodlu platformu."
            },
            "Dystr": {
                "url": "https://dystr.com/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "İş süreçlerini ve veri analizini optimize eden yapay zeka destekli bir platform."
            },
            "Fronty": {
                "url": "https://fronty.com",
                "description": "Görsel tasarımlardan otomatik olarak kod oluşturan yapay zeka tabanlı bir araç."
            },
            "Durable": {
                "url": "https://durable.co",
                "description": "Web sitesi oluşturmayı hızlı ve kolay hale getiren yapay zeka tabanlı bir platform."
            },
            "Softr Studio": {
                "url": "https://studio.softr.io/auth/signin?return_url=%2Fdashboard",
                "description": "Kodu olmayan kullanıcıların web uygulamaları oluşturmasına yardımcı olan bir platform."
            },
            "Stunning": {
                "url": "https://stunning.so/?utm_source=futurepedia&utm_medium=marketplace&utm_campaign=futurepedia",
                "description": "Abonelik yönetimi ve müşteri ilişkileri için yapay zeka destekli bir platform."
            },
            "SiteKick": {
                "url": "https://www.sitekick.ai",
                "description": "Web siteleri ve dijital pazarlama stratejileri oluşturmak için yapay zeka destekli bir platform."
            },
            "GetCody": {
                "url": "https://getcody.ai/auth/login",
                "description": "İçerik oluşturma süreçlerini optimize eden yapay zeka tabanlı bir platform."
            },
            "Daily Dev": {
                "url": "https://app.daily.dev/onboarding",
                "description": "Yazılım geliştiriciler için günlük haberler ve yeni gelişmeleri sunan bir platform."
            },
            "Breach Directory": {
                "url": "https://breachdirectory.org",
                "description": "Veritabanı sızıntılarını ve ihlallerini kontrol edebileceğiniz çevrimiçi bir platform."
            },
            "IP Sorgu": {
                "url": "https://www.ipsorgu.com",
                "description": "IP adresleri ve konum bilgileri hakkında detaylı bilgiler sunan bir araç."
            },
            "DLL-Files": {
                "url": "https://www.dll-files.com",
                "description": "Eksik ya da bozuk DLL dosyalarını bulup indirmenize yardımcı olan bir kaynak."
            },
            "System Requirements Lab": {
                "url": "https://www.systemrequirementslab.com/cyri",
                "description": "Bilgisayarınızın belirli bir oyunu çalıştırıp çalıştıramayacağını test eden bir çevrimiçi araç."
            },
            "Mailinator": {
                "url": "https://www.mailinator.com",
                "description": "Geçici ve anonim e-posta hizmeti sunan bir platform."
            },
            "Zamzar": {
                "url": "https://www.zamzar.com",
                "description": "Dosya formatlarını hızlı bir şekilde dönüştüren çevrimiçi bir araç."
            },
            "Pipl": {
                "url": "https://pipl.com",
                "description": "İnsanlar hakkında derinlemesine arama yapabileceğiniz bir çevrimiçi bilgi kaynağı."
            },
            "What's My Name": {
                "url": "https://whatsmyname.app",
                "description": "Farklı sosyal medya platformlarındaki kullanıcı adlarını aramanıza yardımcı olan bir araç."
            },
            "What is My IP": {
                "url": "https://www.whatismyip.com",
                "description": "İnternete bağlı cihazınızın IP adresini öğrenebileceğiniz bir araç."
            },
            "BugMeNot": {
                "url": "https://bugmenot.com",
                "description": "Üyelik gerektiren sitelere giriş yapmanız için paylaşılmış geçici hesapları sağlayan bir site."
            },
            "Ninite": {
                "url": "https://ninite.com",
                "description": "Birden fazla yazılımı tek bir tıklamayla yüklemenizi sağlayan bir yazılım yöneticisi."
            },
            "TinEye": {
                "url": "https://www.tineye.com",
                "description": "Görsel arama motoru, görselin internette nerelerde kullanıldığını bulmanıza yardımcı olur."
            },
            "TinyURL": {
                "url": "https://tinyurl.com",
                "description": "URL'leri kısaltarak daha paylaşılabilir hale getiren bir araç."
            },
            "Big Ass Message": {
                "url": "https://bigassmessage.com",
                "description": "Büyük ve dikkat çekici mesajlar oluşturup paylaşmanıza olanak tanıyan bir platform."
            },
            "Xnet": {
                "url": "https://www.xnet.se/fd/",
                "description": "Güvenli dosya paylaşımı ve gizlilik odaklı hizmetler sunan bir platform."
            },
            "Darkcoding": {
                "url": "https://darkcoding.net/credit-card-numbers/",
                "description": "Kredi kartı numaralarının yapısını öğrenmenizi sağlayan bir eğitim platformu."
            },
            "DataHub": {
                "url": "https://datahub.io/",
                "description": "Veri setlerini paylaşmanıza ve keşfetmenize olanak tanıyan bir platform."
            },
            "RStudio Cloud": {
                "url": "https://rstudio.cloud/",
                "description": "R programlama dili ile veri analizi yapmanıza olanak tanıyan bulut tabanlı bir platform."
            },
            "DBVisualizer": {
                "url": "https://www.dbvis.com/",
                "description": "SQL sorgularını yönetmek ve görselleştirmek için kullanılan bir araç."
            },
            "Metabase": {
                "url": "https://www.metabase.com/",
                "description": "SQL tabanlı veritabanlarını yönetmenizi ve raporlar oluşturmanızı sağlayan açık kaynaklı bir platform."
            },
            "Mode Analytics": {
                "url": "https://mode.com/",
                "description": "Veri bilimi ve analitik süreçler için işbirliği yapmanızı sağlayan bir SQL analiz platformu."
            },
            "Presto": {
                "url": "https://prestodb.io/",
                "description": "Büyük veri kümelerinde sorgulamalar yapmanızı sağlayan dağıtık SQL motoru."
            },
            "Redash": {
                "url": "https://redash.io/",
                "description": "Veri sorgularını ve raporlamayı kolaylaştıran bir açık kaynaklı veri görselleştirme aracı."
            },
            "Apache Superset": {
                "url": "https://superset.apache.org/",
                "description": "Veri görselleştirme ve veri keşfi için kullanılan açık kaynaklı bir platform."
            },
            "Looker": {
                "url": "https://looker.com/",
                "description": "Veri görselleştirme ve iş zekası çözümleri sunan Google Cloud'a ait bir platform."
            },
            "DBeaver": {
                "url": "https://dbeaver.io/",
                "description": "Birçok veritabanı ile çalışan ve SQL sorguları yönetmenize olanak tanıyan bir veritabanı yönetim aracı."
            },
            "CodeSandbox": {
                "url": "https://codesandbox.io/",
                "description": "Web geliştirme projelerini çevrimiçi olarak oluşturmanıza ve paylaşmanıza olanak tanıyan bir platform."
            },
            "Glitch": {
                "url": "https://glitch.com/",
                "description": "Kendi projelerinizi kolayca geliştirebileceğiniz ve başkalarıyla paylaşabileceğiniz bir çevrimiçi yazılım geliştirme platformu."
            },
            "StackBlitz": {
                "url": "https://stackblitz.com/",
                "description": "Web geliştirme için anında çalışma ortamı sağlayan bulut tabanlı bir kodlama platformu."
            },
            "JSFiddle": {
                "url": "https://jsfiddle.net/",
                "description": "HTML, CSS ve JavaScript kodlarını hızlı bir şekilde test etmenize ve paylaşmanıza olanak tanıyan bir çevrimiçi araç."
            },
            "Vercel": {
                "url": "https://vercel.com/",
                "description": "Web projelerini hızlı ve kolay bir şekilde dağıtmanıza ve barındırmanıza yardımcı olan bulut tabanlı bir platform."
            },
            "Heroku": {
                "url": "https://www.heroku.com/",
                "description": "Web uygulamalarınızı bulut ortamında hızlı bir şekilde geliştirip dağıtmanıza olanak tanıyan bir platform."
            },
            "Firebase": {
                "url": "https://firebase.google.com/",
                "description": "Google tarafından sunulan, mobil ve web uygulamaları için geliştirme ve barındırma hizmetleri sunan bir platform."
            },
            "Netlify": {
                "url": "https://www.netlify.com/",
                "description": "Web projelerini hızlıca dağıtmak ve yönetmek için kullanılan modern bir web geliştirme platformu."
            },
            "Figma": {
                "url": "https://www.figma.com/",
                "description": "Kullanıcı arayüzü (UI) ve kullanıcı deneyimi (UX) tasarımları yapmanıza olanak sağlayan bulut tabanlı tasarım platformu."
            },
            "CodePen": {
                "url": "https://codepen.io/",
                "description": "HTML, CSS ve JavaScript ile anında web projeleri oluşturup paylaşmanıza olanak tanıyan bir çevrimiçi geliştirme platformu."
            },
            "Visual Studio Code": {
                "url": "https://code.visualstudio.com/",
                "description": "Microsoft tarafından sunulan, yazılım geliştirme için kullanılan güçlü ve özelleştirilebilir bir kod editörü."
            },
            "JetBrains IntelliJ IDEA": {
                "url": "https://www.jetbrains.com/idea/",
                "description": "Java ve diğer diller için popüler olan entegre geliştirme ortamı (IDE)."
            },
            "Postman": {
                "url": "https://www.postman.com/",
                "description": "API geliştirme ve test etme süreçlerini yönetmenizi sağlayan bir araç."
            },
            "PyCharm": {
                "url": "https://www.jetbrains.com/pycharm/",
                "description": "Python programlama dili için JetBrains tarafından sunulan profesyonel bir geliştirme ortamı."
            },
            "Sourcetree": {
                "url": "https://www.sourcetreeapp.com/",
                "description": "Git depolarını kolayca yönetmenize olanak tanıyan ücretsiz bir Git istemcisi."
            },
            "Trello": {
                "url": "https://trello.com/",
                "description": "Proje yönetimi ve iş takibi için kullanılan görsel işbirliği aracı."
            },
            "Asana": {
                "url": "https://asana.com/",
                "description": "Takım projelerini yönetmek, izlemek ve düzenlemek için kullanılan bir görev yönetimi platformu."
            },
            "Jenkins": {
                "url": "https://www.jenkins.io/",
                "description": "Yazılım projeleri için sürekli entegrasyon ve teslimat süreçlerini yönetmenizi sağlayan açık kaynaklı bir otomasyon sunucusu."
            },
            "GitLab": {
                "url": "https://about.gitlab.com/",
                "description": "Git tabanlı depolama ve yazılım geliştirme projeleri için entegre bir çözüm sunan platform."
            },
            "Bitbucket": {
                "url": "https://bitbucket.org/",
                "description": "Git ve Mercurial kullanan yazılım projeleri için kod depolama ve işbirliği platformu."
            },
            "CircleCI": {
                "url": "https://circleci.com/",
                "description": "Sürekli entegrasyon ve sürekli teslimat (CI/CD) süreçlerini yönetmenizi sağlayan bir yazılım otomasyon aracı."
            },
            "Docker": {
                "url": "https://www.docker.com/",
                "description": "Yazılım projelerini kapsülleyip çalıştırabileceğiniz konteyner tabanlı platform."
            },
            "Kubernetes": {
                "url": "https://kubernetes.io/",
                "description": "Uygulamaları otomatik olarak yönetmek, dağıtmak ve ölçeklemek için kullanılan konteyner düzenleme aracı."
            },
            "Jira": {
                "url": "https://www.atlassian.com/software/jira",
                "description": "Yazılım projelerini yönetmek ve takip etmek için kullanılan popüler bir proje yönetim aracı."
            },
            "Swagger": {
                "url": "https://swagger.io/",
                "description": "API'ler oluşturmak, tasarlamak ve test etmek için kullanılan bir geliştirme aracı."
            },
            "Redmine": {
                "url": "https://www.redmine.org/",
                "description": "Proje yönetimi ve hata takip süreçlerini yönetmek için kullanılan açık kaynaklı bir araç."
            },
            "Apache Maven": {
                "url": "https://maven.apache.org/",
                "description": "Java projeleri için otomasyon aracı, bağımlılık yönetimi ve proje oluşturma desteği sunar."
            },
            "Gradle": {
                "url": "https://gradle.org/",
                "description": "Java, Kotlin ve diğer diller için kullanılan proje otomasyon ve derleme aracı."
            },
            "Travis CI": {
                "url": "https://travis-ci.org/",
                "description": "Açık kaynaklı projeler için sürekli entegrasyon ve teslimat hizmeti sunan bir platform."
            },
            "Vagrant": {
                "url": "https://www.vagrantup.com/",
                "description": "Sanal makineleri hızlı ve verimli bir şekilde oluşturan ve yönetmenize olanak tanıyan bir yazılım aracı."
            },
            "Puppet": {
                "url": "https://puppet.com/",
                "description": "IT altyapısını otomatikleştirmek için kullanılan konfigürasyon yönetimi ve dağıtım aracı."
            },
            "Chef": {
                "url": "https://www.chef.io/",
                "description": "Altyapı yönetimi ve otomasyon çözümleri sunan bir yazılım aracı."
            },
            "Ansible": {
                "url": "https://www.ansible.com/",
                "description": "IT otomasyon aracı, sistem konfigürasyonu ve yazılım dağıtımı için kullanılır."
            },
            "Sentry": {
                "url": "https://sentry.io/",
                "description": "Uygulamalardaki hataları ve performans sorunlarını izlemek ve analiz etmek için kullanılan bir hata izleme aracı."
            },
            "ElasticSearch": {
                "url": "https://www.elastic.co/elasticsearch/",
                "description": "Gerçek zamanlı veri analizi ve arama motoru çözümleri sunan bir platform."
            },
            "Logstash": {
                "url": "https://www.elastic.co/logstash/",
                "description": "Log verilerini toplamak, dönüştürmek ve analiz etmek için kullanılan açık kaynaklı veri işleme aracı."
            },
            "Grafana": {
                "url": "https://grafana.com/",
                "description": "Sistem metriklerini ve uygulama performansını izlemek için kullanılan açık kaynaklı bir izleme platformu."
            },
            "Prometheus": {
                "url": "https://prometheus.io/",
                "description": "Sistem ve servisleri izlemek için kullanılan açık kaynaklı bir izleme ve alarm oluşturma aracı."
            },
            "Tableau": {
                "url": "https://www.tableau.com/",
                "description": "Veri görselleştirme ve iş zekası çözümleri sunan popüler bir araç."
            },
            "Airflow": {
                "url": "https://airflow.apache.org/",
                "description": "Veri akışlarını planlamak, izlemek ve yönetmek için kullanılan açık kaynaklı bir iş akışı yönetim aracı."
            },
            "New Relic": {
                "url": "https://newrelic.com/",
                "description": "Uygulama performansını ve sistem metriklerini izleyip analiz eden bir platform."
            },
            "Cloudflare": {
                "url": "https://www.cloudflare.com/",
                "description": "Web uygulamaları için güvenlik, içerik dağıtım ağı (CDN) ve performans iyileştirme çözümleri sunan bir platform."
            },
            "Heroku": {
                "url": "https://www.heroku.com/",
                "description": "Web uygulamaları geliştirmek ve barındırmak için bulut tabanlı bir platform."
            },
            "Fly.io": {
                "url": "https://fly.io/",
                "description": "Web uygulamaları için küresel dağıtım ve barındırma hizmeti sunan bulut platformu."
            },
            "Netlify CMS": {
                "url": "https://www.netlifycms.org/",
                "description": "Statik siteler için içerik yönetim sistemi (CMS) sunan bir platform."
            },
            "Terraform": {
                "url": "https://www.terraform.io/",
                "description": "Altyapıyı kod olarak yönetmenize olanak sağlayan açık kaynaklı bir otomasyon aracı."
            },
            "Consul": {
                "url": "https://www.consul.io/",
                "description": "Dağıtık sistemlerde servis keşfi, konfigürasyon yönetimi ve izleme sunan bir platform."
            },
            "Jenkins": {
                "url": "https://www.jenkins.io/",
                "description": "Sürekli entegrasyon ve teslimat süreçlerini yönetmek için kullanılan açık kaynaklı otomasyon sunucusu."
            },
            "Postman": {
                "url": "https://www.postman.com/",
                "description": "API geliştirme ve test etme süreçlerini yönetmenizi sağlayan bir araç."
            },
            "SwaggerHub": {
                "url": "https://swagger.io/tools/swaggerhub/",
                "description": "API tasarımı ve dokümantasyonu için kullanılan bir platform."
            },
            "Katalon Studio": {
                "url": "https://www.katalon.com/",
                "description": "Web, mobil ve API test otomasyonu için kullanılan hepsi bir arada test çözümü."
            },
            "Appium": {
                "url": "http://appium.io/",
                "description": "Mobil uygulamalar için açık kaynaklı otomasyon testi platformu."
            },
            "Cypress": {
                "url": "https://www.cypress.io/",
                "description": "Modern web uygulamaları için uçtan uca test otomasyonu sağlayan bir araç."
            },
            "LambdaTest": {
                "url": "https://www.lambdatest.com/",
                "description": "Çapraz tarayıcı testleri yapmanızı sağlayan bulut tabanlı bir platform."
            },
            "Sauce Labs": {
                "url": "https://saucelabs.com/",
                "description": "Web ve mobil uygulamalar için bulut tabanlı test platformu, çapraz tarayıcı ve cihaz testleri sunar."
            },
            "QTest": {
                "url": "https://www.tricentis.com/qtest/",
                "description": "Test yönetimi ve izleme süreçlerini kolaylaştıran bulut tabanlı bir yazılım."
            },
            "BrowserStack": {
                "url": "https://www.browserstack.com/",
                "description": "Gerçek cihazlar üzerinde web ve mobil uygulamaları test etmek için kullanılan platform."
            },
            "Robot Framework": {
                "url": "https://robotframework.org/",
                "description": "Açık kaynaklı bir test otomasyon çerçevesi, özellikle kabul testi için kullanılır."
            },
            "JUnit": {
                "url": "https://junit.org/junit5/",
                "description": "Java dili için popüler bir test çerçevesi, birim testleri yazmak ve çalıştırmak için kullanılır."
            },
            "TestRail": {
                "url": "https://www.gurock.com/testrail/",
                "description": "Yazılım test süreçlerini izlemek ve yönetmek için kullanılan bir test yönetim aracı."
            },
            "Zephyr": {
                "url": "https://www.getzephyr.com/",
                "description": "Jira ile entegre çalışan, test yönetimi süreçlerini izlemeye yardımcı olan bir araç."
            }
        },
        "Sunum Hazırlama Yapay Zeka": {
            "AhaSlides Presenter": {
                "url": "https://presenter.ahaslides.com/pages/login?redirect=%2Fpresentation%2F5016892",
                "description": "Etkileşimli sunumlar ve anketler oluşturmanızı sağlayan yapay zeka destekli platform."
            },
            "Tome": {
                "url": "https://tome.app/asd-723",
                "description": "Yapay zeka ile desteklenen dinamik ve etkileşimli sunumlar oluşturmanızı sağlayan bir platform."
            },
            "Gamma": {
                "url": "https://gamma.app",
                "description": "Sunum, belge ve raporlar için yapay zeka tabanlı bir içerik oluşturma platformu."
            },
            "Beautiful.ai": {
                "url": "https://www.beautiful.ai/",
                "description": "Sunumları hızlı ve şık bir şekilde oluşturmanıza yardımcı olan yapay zeka destekli bir araç."
            },
            "Slidebean": {
                "url": "https://slidebean.com/",
                "description": "Sunumları otomatik olarak düzenleyen ve optimize eden yapay zeka tabanlı bir sunum hazırlama platformu."
            },
            "Visme": {
                "url": "https://www.visme.co/",
                "description": "Sunumlar, infografikler ve raporlar oluşturmak için kullanılan kapsamlı bir içerik hazırlama platformu."
            },
            "Zoho Show": {
                "url": "https://www.zoho.com/show/",
                "description": "Sunumlar hazırlamak ve işbirliği yapmak için kullanılan bulut tabanlı bir platform."
            },
            "Pitch": {
                "url": "https://pitch.com/",
                "description": "Takım çalışmasına uygun, modern ve yapay zeka destekli bir sunum hazırlama aracı."
            },
            "Canva": {
                "url": "https://www.canva.com/",
                "description": "Tasarım odaklı sunumlar hazırlamanıza yardımcı olan, geniş şablon seçenekleri sunan popüler bir platform."
            },
            "Prezi": {
                "url": "https://prezi.com/",
                "description": "Etkileşimli ve dinamik sunumlar oluşturmanızı sağlayan popüler bir araç, geleneksel slayt gösteriminden farklı bir deneyim sunar."
            }
        },
        "Diğer": {
            "Full Matches Replay": {
                "url": "https://fullmatchsreplay.com",
                "description": "Futbol ve diğer spor karşılaşmalarının tam tekrarlarını izleyebileceğiniz bir site."
            },
            "IMSDB": {
                "url": "https://imsdb.com",
                "description": "Popüler filmlerin ve dizilerin senaryolarını bulabileceğiniz bir veritabanı."
            },
            "Fake Detail": {
                "url": "https://fakedetail.com",
                "description": "Sahte kimlik ve kişisel bilgiler oluşturmanıza imkan tanıyan bir araç."
            },
            "Explore Live Cams": {
                "url": "https://explore.org/livecams",
                "description": "Dünyanın dört bir yanından canlı doğa ve hayvan kameralarına erişebileceğiniz bir site."
            },
            "PimEyes": {
                "url": "https://pimeyes.com/en",
                "description": "Yüz tanıma teknolojisi kullanarak fotoğrafları aramanıza olanak tanıyan bir site."
            },
            "Likewise": {
                "url": "https://likewise.com",
                "description": "Film, dizi, kitap ve podcast önerileri almak için kullanılan bir platform."
            },
            "Muscle Wiki": {
                "url": "https://musclewiki.com",
                "description": "Farklı kas grupları için egzersizleri detaylı şekilde sunan bir rehber."
            },
            "Editor MD": {
                "url": "https://pandao.github.io/editor.md/en.html",
                "description": "Markdown formatında yazılar yazmanızı ve düzenlemenizi sağlayan bir çevrimiçi editör."
            },
            "SimCompanies": {
                "url": "https://www.simcompanies.com/tr/",
                "description": "Ekonomik simülasyonlar yaparak şirket yönetmenize imkan veren bir strateji oyunu."
            },
            "Formula Bot": {
                "url": "https://formulabot.com",
                "description": "Excel ve Google Sheets formüllerini hızlı bir şekilde oluşturmanıza yardımcı olan yapay zeka destekli araç."
            },
            "Imgyukle": {
                "url": "https://imgyukle.com",
                "description": "Kolay ve hızlı bir şekilde görsellerinizi yükleyip paylaşmanıza olanak tanıyan platform."
            },
            "Hizli Resim": {
                "url": "https://hizliresim.com",
                "description": "Resimlerinizi hızlı bir şekilde yükleyip paylaşabileceğiniz bir çevrimiçi araç."
            },
            "Convertio": {
                "url": "https://convertio.co/tr/mp4-mp3/",
                "description": "Dosya formatlarını dönüştürmenize yardımcı olan bir çevrimiçi platform."
            },
            "Parrot AI": {
                "url": "https://app.parrot.ai/login?next=%2Fcalendar",
                "description": "Yapay zeka destekli sesli not ve toplantı yönetimi platformu."
            },
            "Speedtest": {
                "url": "https://www.speedtest.net",
                "description": "İnternet hızınızı test edebileceğiniz popüler bir çevrimiçi araç."
            },
            "Ilac Rehberi": {
                "url": "https://www.ilacrehberi.com",
                "description": "Türkiye'de satılan ilaçlar hakkında bilgi alabileceğiniz bir kaynak."
            },
            "IMDb": {
                "url": "https://www.imdb.com",
                "description": "Film, dizi ve oyuncular hakkında geniş bilgi sağlayan dünyanın en popüler veritabanı."
            },
            "TradingView": {
                "url": "https://tr.tradingview.com",
                "description": "Finansal piyasa analizleri ve grafikler sunan bir platform."
            },
            "LinkedIn": {
                "url": "https://www.linkedin.com",
                "description": "Profesyonel ağ kurma ve iş fırsatları bulma imkanı sunan sosyal ağ platformu."
            },
            "Kariyer Net": {
                "url": "https://www.kariyer.net",
                "description": "Türkiye'nin önde gelen iş ve kariyer fırsatları platformu."
            },
            "Google Maps": {
                "url": "https://www.google.com/maps/@37.02784,35.3042432,12z?entry=ttu",
                "description": "Harita ve yol tarifleri için kullanılan Google'ın popüler hizmeti."
            },
            "Weather": {
                "url": "https://weather.com/tr-TR/kisisel/bugun/l/TUXX0002:1:TU",
                "description": "Hava durumu tahminlerini sağlayan bir platform."
            },
            "Amazon Türkiye": {
                "url": "https://www.amazon.com.tr",
                "description": "Geniş ürün yelpazesi sunan Amazon'un Türkiye şubesi."
            },
            "Wikipedia": {
                "url": "https://www.wikipedia.org",
                "description": "Dünyanın en büyük açık ansiklopedisi."
            },
            "WhatsApp": {
                "url": "https://www.whatsapp.com",
                "description": "Popüler mesajlaşma ve arama uygulaması."
            },
            "Ekşi Sözlük": {
                "url": "https://eksisozluk.com",
                "description": "Türkiye'nin en büyük kullanıcı katkılı sözlük platformu."
            },
            "WPMavi": {
                "url": "https://wpmavi.com/blog/en-cok-tiklanan-siteler.html",
                "description": "En çok tıklanan web siteleri hakkında bilgi sunan bir blog."
            },
            "Transkriptor": {
                "url": "https://app.transkriptor.com/dashboard",
                "description": "Ses dosyalarını metne çevirmenize olanak tanıyan bir araç."
            },
            "Wisdolia": {
                "url": "https://app.wisdolia.com",
                "description": "Not alma ve öğrenme süreçlerinizi optimize eden yapay zeka destekli bir platform."
            },
            "Halk Arz": {
                "url": "https://halkarz.com",
                "description": "Türkiye'deki halka arzlar hakkında bilgi sunan bir platform."
            },
            "FutureMe": {
                "url": "https://www.futureme.org",
                "description": "Kendinize gelecekte bir tarihe mektup göndermenizi sağlayan bir site."
            },
            "Neal.fun": {
                "url": "https://neal.fun",
                "description": "Eğlenceli ve ilginç çevrimiçi oyunlar ve deneyimler sunan bir site."
            },
            "Window-Swap": {
                "url": "https://www.window-swap.com",
                "description": "Dünyanın farklı yerlerinden insanların pencerelerinden görüntüleri izleyebileceğiniz bir platform."
            },
            "Plane Crash Info": {
                "url": "https://www.planecrashinfo.com",
                "description": "Tarihi uçak kazaları hakkında bilgi ve raporlar sunan bir site."
            },
            "Age Geek": {
                "url": "https://www.agegeek.com",
                "description": "Yaş ve doğum tarihi ile ilgili çeşitli istatistikleri hesaplamanıza yardımcı olan bir site."
            },
            "Bird Hunt": {
                "url": "https://birdhunt.huntintel.io",
                "description": "Kuş avına dair çeşitli stratejileri ve bilgileri içeren bir platform."
            },
            "Unlisted Videos": {
                "url": "https://unlistedvideos.com",
                "description": "YouTube üzerinde liste dışı bırakılmış videoları arayabileceğiniz bir site."
            },
            "Cracked": {
                "url": "https://www.crisisgroup.org/crisiswatch",
                "description": "Dünya genelindeki politik krizler hakkında analizler sunan bir site."
            },
            "Crisis Group CrisisWatch": {
                "url": "https://www.cracked.com",
                "description": "Kültür, medya ve popüler olaylar hakkında mizahi içerikler sunan site."
            },
            "Malt FM": {
                "url": "https://malt.fm",
                "description": "İnternetten radyo yayını dinleyebileceğiniz bir platform."
            },
            "Best Similar": {
                "url": "https://bestsimilar.com",
                "description": "İzlediğiniz film ya da dizilere benzer öneriler sunan bir site."
            },
            "Çizgi Diyarı": {
                "url": "https://www.cizgidiyari.com/forum/",
                "description": "Çizgi roman meraklılarına yönelik forum ve paylaşım platformu."
            },
            "All My Faves": {
                "url": "https://allmyfaves.com",
                "description": "Popüler web sitelerinin kategorilere ayrıldığı bir internet dizini."
            },
            "Xtranormal": {
                "url": "https://www.xtranormal.com",
                "description": "Çevrimiçi animasyon ve hikaye anlatımı yapmanıza olanak tanıyan platform."
            },
            "The Oatmeal": {
                "url": "https://theoatmeal.com",
                "description": "Komik çizgi romanlar ve mizahi içeriklerle dolu bir site."
            },
            "Will Robots Take My Job?": {
                "url": "https://willrobotstakemyjob.com",
                "description": "Yapay zekanın işiniz üzerindeki etkisini ölçmenizi sağlayan bir araç."
            },
            "Nobody.live": {
                "url": "https://nobody.live",
                "description": "Hiç kimseyi izleyebileceğiniz ilginç bir canlı yayın deneyimi."
            },
            "OCEARCH Tracker": {
                "url": "https://www.ocearch.org/tracker/",
                "description": "Köpek balıkları ve diğer deniz canlılarını takip edebileceğiniz bir platform."
            },
            "HowStuffWorks": {
                "url": "https://www.howstuffworks.com",
                "description": "Bilim, teknoloji, kültür ve daha birçok konuda detaylı bilgiler sunan popüler bir site."
            },
            "Internet Archive": {
                "url": "https://archive.org",
                "description": "Eski web sitelerinden dijital kitaplara kadar geniş bir arşiv sunan bir platform."
            },
            "Shodan": {
                "url": "https://www.shodan.io",
                "description": "İnternete bağlı cihazları arayarak güvenlik açıklarını analiz eden bir arama motoru."
            },
            "Wayback Machine": {
                "url": "https://web.archive.org",
                "description": "Eski web sitelerini görmek ve geçmişe dair internet verilerini incelemek için kullanabileceğiniz bir araç."
            },
            "Lifehacker": {
                "url": "https://lifehacker.com",
                "description": "Günlük hayatınızı kolaylaştıracak pratik bilgiler ve ipuçları sunan bir blog."
            },
            "Tiny Scanner": {
                "url": "https://www.appxy.com/tiny-scanner",
                "description": "Telefonunuzu taşınabilir bir tarayıcıya dönüştüren bir uygulama."
            },
            "Project Gutenberg": {
                "url": "https://www.gutenberg.org",
                "description": "Ücretsiz olarak erişebileceğiniz geniş bir dijital kitap arşivi sunan platform."
            },
            "Hacker News": {
                "url": "https://news.ycombinator.com",
                "description": "Teknoloji, yazılım ve girişimcilik dünyası hakkında güncel haberler ve tartışmalar sunan bir platform."
            },
            "Mental Floss": {
                "url": "https://www.mentalfloss.com",
                "description": "İlginç bilgiler, tarih, bilim ve kültürel içerikler sunan popüler bir bilgi sitesi."
            },
            "Instructables": {
                "url": "https://www.instructables.com",
                "description": "Kullanıcıların DIY (Kendin Yap) projelerini paylaştığı bir platform."
            },
            "Open Culture": {
                "url": "https://www.openculture.com",
                "description": "Ücretsiz eğitim materyalleri, online kurslar, kitaplar ve filmler sunan kültürel bir site."
            },
            "Coolors": {
                "url": "https://coolors.co",
                "description": "Renk paletleri oluşturmanıza ve uyumlu renkler bulmanıza yardımcı olan bir araç."
            },
            "FlightAware": {
                "url": "https://www.flightaware.com",
                "description": "Canlı uçuş takibi ve havayolu hareketleri hakkında bilgi sunan bir platform."
            },
            "Atlas Obscura": {
                "url": "https://www.atlasobscura.com",
                "description": "Dünyanın en sıra dışı ve ilginç yerlerini keşfetmenizi sağlayan gezi rehberi."
            },
            "Udemy": {
                "url": "https://www.udemy.com",
                "description": "Online eğitimler ve kurslar sunan geniş kapsamlı bir platform."
            },
            "Coursera": {
                "url": "https://www.coursera.org",
                "description": "Üniversiteler ve kurumlar tarafından sunulan online kurslar ve sertifika programları."
            },
            "TED": {
                "url": "https://www.ted.com",
                "description": "Bilim, teknoloji, kültür ve inovasyon konularında kısa ve ilham verici konuşmalar sunan platform."
            },
            "Duolingo": {
                "url": "https://www.duolingo.com",
                "description": "Eğlenceli ve etkileşimli derslerle yabancı dil öğrenmenizi sağlayan uygulama."
            },
            "Codeacademy": {
                "url": "https://www.codecademy.com",
                "description": "Çevrimiçi programlama ve yazılım geliştirme dersleri sunan platform."
            },
            "Smithsonian": {
                "url": "https://www.si.edu",
                "description": "Smithsonian Enstitüsü'ne ait müzeler, araştırmalar ve sergilere dair bilgilere ulaşabileceğiniz platform."
            },
            "Patreon": {
                "url": "https://www.patreon.com",
                "description": "Yaratıcıların destekçileri tarafından finanse edilmesini sağlayan bir platform."
            },
            "Stack Overflow": {
                "url": "https://stackoverflow.com",
                "description": "Programlama ve yazılım geliştirme konularında soru-cevap odaklı bir topluluk."
            },
            "Fiverr": {
                "url": "https://www.fiverr.com",
                "description": "Freelance hizmetler sunan ve arayan kişileri bir araya getiren platform."
            },
            "Canva": {
                "url": "https://www.canva.com",
                "description": "Grafik tasarımlar ve sunumlar oluşturmanıza olanak tanıyan kullanıcı dostu bir platform."
            },
            "Remove.bg": {
                "url": "https://www.remove.bg",
                "description": "Görsellerin arka planını kolayca kaldırmanıza yardımcı olan çevrimiçi araç."
            },
            "Jitsi": {
                "url": "https://meet.jit.si",
                "description": "Ücretsiz ve açık kaynaklı video konferans uygulaması."
            },
            "LibriVox": {
                "url": "https://librivox.org",
                "description": "Kamu malı sesli kitapları ücretsiz olarak sunan gönüllü tabanlı bir platform."
            },
            "Project Euler": {
                "url": "https://projecteuler.net",
                "description": "Matematik ve programlama problemleri içeren bir meydan okuma platformu."
            },
            "Speedtest by Ookla": {
                "url": "https://www.speedtest.net",
                "description": "İnternet hızınızı ölçebileceğiniz popüler bir platform."
            },
            "Notion": {
                "url": "https://www.notion.so",
                "description": "Not alma, görev yönetimi ve işbirliği için hepsi bir arada dijital bir platform."
            },
            "Scribd": {
                "url": "https://www.scribd.com",
                "description": "E-kitaplar, sesli kitaplar ve belgeler bulabileceğiniz abonelik tabanlı bir platform."
            },
            "IFTTT": {
                "url": "https://ifttt.com",
                "description": "Farklı uygulamalar ve cihazlar arasında otomasyonlar oluşturmanıza olanak tanıyan bir araç."
            },
            "Unsplash": {
                "url": "https://unsplash.com",
                "description": "Yüksek kaliteli, telifsiz fotoğraflar sunan bir platform."
            },
            "Alternativeto": {
                "url": "https://alternativeto.net",
                "description": "Popüler yazılım ve hizmetlere alternatifler bulmanızı sağlayan bir platform."
            },
            "WeTransfer": {
                "url": "https://wetransfer.com",
                "description": "Büyük dosyaları kolayca paylaşabileceğiniz popüler bir dosya transfer aracı."
            },
            "Grammarly": {
                "url": "https://www.grammarly.com",
                "description": "Yazım ve dilbilgisi hatalarını düzelten yapay zeka destekli bir yazım aracı."
            },
            "Trello": {
                "url": "https://trello.com",
                "description": "Proje yönetimi ve görev takibi için kullanılan görsel bir organizasyon aracı."
            },
            "Slack": {
                "url": "https://slack.com",
                "description": "Takımlar ve organizasyonlar için mesajlaşma ve işbirliği platformu."
            },
            "LastPass": {
                "url": "https://www.lastpass.com",
                "description": "Şifre yönetimi ve güvenli parola saklama hizmeti sunan bir platform."
            },
            "Zoom": {
                "url": "https://zoom.us",
                "description": "Video konferans ve sanal toplantılar için kullanılan popüler bir platform."
            },
            "Hootsuite": {
                "url": "https://hootsuite.com",
                "description": "Sosyal medya yönetimi ve planlama aracı."
            },
            "Bitly": {
                "url": "https://bitly.com",
                "description": "URL kısaltma ve bağlantı izleme hizmeti sunan bir araç."
            },
            "PayPal": {
                "url": "https://www.paypal.com",
                "description": "Güvenli ve hızlı ödeme yapmanızı sağlayan çevrimiçi ödeme platformu."
            },
            "Eventbrite": {
                "url": "https://www.eventbrite.com",
                "description": "Etkinlik organize etme ve bilet satışı yapma platformu."
            },
            "Buffer": {
                "url": "https://buffer.com",
                "description": "Sosyal medya içeriklerinizi planlayıp otomatik olarak paylaşmanıza imkan tanıyan bir platform."
            },
            "CanIRank": {
                "url": "https://www.canirank.com",
                "description": "SEO optimizasyonu ve rakip analizi yapmanızı sağlayan bir araç."
            },
            "Calendly": {
                "url": "https://calendly.com",
                "description": "Toplantılarınızı organize edip zamanlama yapmanızı kolaylaştıran bir araç."
            },
            "Asana": {
                "url": "https://asana.com",
                "description": "Proje ve görev yönetimi için kullanılan güçlü bir yazılım."
            },
            "MindMeister": {
                "url": "https://www.mindmeister.com",
                "description": "Zihin haritaları oluşturmanıza yardımcı olan bir platform."
            },
            "SurveyMonkey": {
                "url": "https://www.surveymonkey.com",
                "description": "Anket ve araştırma yapmanızı sağlayan çevrimiçi anket aracı."
            },
            "Typeform": {
                "url": "https://www.typeform.com",
                "description": "Kullanıcı dostu formlar ve anketler oluşturmanızı sağlayan platform."
            },
            "Medium": {
                "url": "https://medium.com",
                "description": "Farklı konularda yazı ve makaleler yayınlanan bir platform."
            },
            "Notepad++": {
                "url": "https://notepad-plus-plus.org",
                "description": "Geliştiriciler ve yazarlar için ücretsiz bir metin düzenleyici."
            },
            "Wikihow": {
                "url": "https://www.wikihow.com",
                "description": "Farklı konularda rehberler ve 'nasıl yapılır' makaleleri sunan bir site."
            },
            "Flipboard": {
                "url": "https://flipboard.com",
                "description": "Haberler, makaleler ve blog yazılarını kişisel ilgi alanlarınıza göre derleyen bir platform."
            },
            "Evernote": {
                "url": "https://evernote.com",
                "description": "Not alma ve organize olma amaçlı kullanılan bir dijital defter uygulaması."
            },
            "Feedly": {
                "url": "https://feedly.com",
                "description": "Haber ve blog içeriklerini takip etmenizi sağlayan bir RSS okuyucu."
            },
            "TinyPNG": {
                "url": "https://tinypng.com",
                "description": "Görsellerin boyutunu kalitesini koruyarak sıkıştırmanıza olanak tanıyan bir çevrimiçi araç."
            },
            "Pixabay": {
                "url": "https://pixabay.com",
                "description": "Telifsiz yüksek çözünürlüklü fotoğraflar ve videolar sunan bir site."
            },
            "Cloudflare": {
                "url": "https://www.cloudflare.com",
                "description": "Web sitelerini güvence altına almak ve hızlandırmak için kullanılan bir bulut hizmeti."
            },
            "Namecheap": {
                "url": "https://www.namecheap.com",
                "description": "Domain satın alabileceğiniz ve barındırma hizmeti sunan bir platform."
            },
            "MindNode": {
                "url": "https://www.mindnode.com",
                "description": "Zihin haritaları oluşturmanıza olanak tanıyan bir uygulama."
            },
            "Quora": {
                "url": "https://www.quora.com",
                "description": "İnsanların çeşitli konularda soru sorduğu ve cevaplar aldığı bir platform."
            },
            "Coursera": {
                "url": "https://www.coursera.org",
                "description": "Dünyanın en iyi üniversitelerinden çevrimiçi kurslar ve sertifikalar sunan platform."
            },
            "Udacity": {
                "url": "https://www.udacity.com",
                "description": "Teknoloji odaklı çevrimiçi kurslar sunan bir eğitim platformu."
            },
            "Skillshare": {
                "url": "https://www.skillshare.com",
                "description": "Yaratıcı beceriler ve meslek edinme konusunda kurslar sunan bir çevrimiçi öğrenme platformu."
            },
            "Basecamp": {
                "url": "https://basecamp.com",
                "description": "Proje yönetimi ve işbirliği için kullanılan bir uygulama."
            },
            "Toggl": {
                "url": "https://toggl.com",
                "description": "Zaman takip uygulaması, özellikle iş ve projeler için kullanışlıdır."
            },
            "Pocket": {
                "url": "https://getpocket.com",
                "description": "İnternette bulduğunuz içerikleri daha sonra okumak veya izlemek için kaydetmenize olanak tanıyan bir araç."
            },
            "Gravatar": {
                "url": "https://en.gravatar.com",
                "description": "Çevrimiçi kimliğiniz için global olarak tanınan avatarlar oluşturmanıza yardımcı olan bir platform."
            },
            "Coggle": {
                "url": "https://coggle.it",
                "description": "Zihin haritaları ve şemalar oluşturmanıza olanak sağlayan bir platform."
            },
            "Pocket Casts": {
                "url": "https://www.pocketcasts.com",
                "description": "Podcast dinlemek ve yönetmek için kullanılan popüler bir uygulama."
            },
            "SoundCloud": {
                "url": "https://soundcloud.com",
                "description": "Müzik ve ses dosyalarını paylaşabileceğiniz ve dinleyebileceğiniz bir platform."
            },
            "Mixcloud": {
                "url": "https://www.mixcloud.com",
                "description": "DJ setleri ve radyo programlarını dinleyebileceğiniz bir platform."
            },
            "Weebly": {
                "url": "https://www.weebly.com",
                "description": "Web sitesi oluşturmanıza yardımcı olan kolay kullanımlı bir platform."
            },
            "Squarespace": {
                "url": "https://www.squarespace.com",
                "description": "Web sitesi oluşturmak için kapsamlı şablonlar sunan bir platform."
            },
            "Prezi": {
                "url": "https://prezi.com",
                "description": "Etkileşimli sunumlar oluşturmanıza yardımcı olan bir platform."
            },
            "SlideShare": {
                "url": "https://www.slideshare.net",
                "description": "Sunumlar, belgeler ve infografikler paylaşabileceğiniz bir platform."
            },
            "Hemingway Editor": {
                "url": "http://www.hemingwayapp.com",
                "description": "Yazılarınızı daha okunabilir ve sade hale getirmenize yardımcı olan bir araç."
            },
            "Visme": {
                "url": "https://www.visme.co",
                "description": "Sunumlar, infografikler ve görseller oluşturmanıza yardımcı olan bir platform."
            },
            "Behance": {
                "url": "https://www.behance.net",
                "description": "Tasarımcıların projelerini sergileyebileceği ve ilham alabileceği bir platform."
            },
            "Dribbble": {
                "url": "https://dribbble.com",
                "description": "Tasarım ve yaratıcı projeler paylaşabileceğiniz bir topluluk."
            },
            "Product Hunt": {
                "url": "https://www.producthunt.com",
                "description": "Yeni ürün ve yazılımların keşfedilip oylandığı popüler bir platform."
            },
            "AngelList": {
                "url": "https://angel.co",
                "description": "Startuplar ve yatırımcıları buluşturmayı hedefleyen bir iş platformu."
            },
            "Glassdoor": {
                "url": "https://www.glassdoor.com",
                "description": "İş ilanları ve şirket incelemeleri sunan bir kariyer sitesi."
            },
            "Kickstarter": {
                "url": "https://www.kickstarter.com",
                "description": "Projelerin kitlesel fonlamayla hayata geçirilmesini sağlayan bir platform."
            },
            "Indiegogo": {
                "url": "https://www.indiegogo.com",
                "description": "Kitlesel fonlama kampanyaları ile yeni projeleri destekleyebileceğiniz bir platform."
            },
            "Canva for Education": {
                "url": "https://www.canva.com/education",
                "description": "Eğitimciler için ücretsiz görsel içerik hazırlama araçları sunan platform."
            },
            "Miro": {
                "url": "https://miro.com",
                "description": "Takım çalışması için dijital beyaz tahta ve işbirliği araçları sunan bir platform."
            },
            "Google Keep": {
                "url": "https://keep.google.com",
                "description": "Notlarınızı ve yapılacaklar listelerinizi düzenli tutabileceğiniz bir araç."
            },
            "Todoist": {
                "url": "https://todoist.com",
                "description": "Görev yönetimi ve yapılacaklar listesi oluşturma uygulaması."
            },
            "Doodle": {
                "url": "https://doodle.com",
                "description": "Toplantı ve etkinlikler için uygun zamanlama belirlemenize olanak tanıyan bir araç."
            },
            "ZoomIt": {
                "url": "https://zoomit.ir",
                "description": "Teknoloji haberleri, incelemeler ve ürün karşılaştırmaları sunan bir platform."
            },
            "TechCrunch": {
                "url": "https://techcrunch.com",
                "description": "Teknoloji dünyasındaki en son haberleri ve gelişmeleri takip edebileceğiniz bir site."
            },
            "The Verge": {
                "url": "https://www.theverge.com",
                "description": "Teknoloji, bilim, sanat ve kültür üzerine haberler ve incelemeler sunan bir platform."
            },
            "MakeUseOf": {
                "url": "https://www.makeuseof.com",
                "description": "Teknoloji araçları, yazılım önerileri ve rehberler sunan bir site."
            },
            "How-To Geek": {
                "url": "https://www.howtogeek.com",
                "description": "Teknoloji ve bilgisayarlar hakkında öğretici içerikler sunan bir platform."
            },
            "Envato Elements": {
                "url": "https://elements.envato.com",
                "description": "Yaratıcı projeleriniz için sınırsız şablon, görsel ve araç sağlayan bir platform."
            },
            "CodePen": {
                "url": "https://codepen.io",
                "description": "Web geliştiricileri için önizleme ve paylaşma araçları sunan bir çevrimiçi kod editörü."
            },
            "Overleaf": {
                "url": "https://www.overleaf.com",
                "description": "Akademik yazılar ve LaTeX belgeleri oluşturmanızı sağlayan çevrimiçi bir platform."
            },
            "Gravit Designer": {
                "url": "https://designer.io",
                "description": "Grafik tasarım projeleri oluşturmak için kullanılan ücretsiz bir araç."
            },
            "Coolors": {
                "url": "https://coolors.co",
                "description": "Renk paletleri oluşturmanıza yardımcı olan çevrimiçi bir araç."
            },
            "Gumroad": {
                "url": "https://gumroad.com",
                "description": "Dijital içerik üreticileri için ürün satışı ve dağıtımı sağlayan bir platform."
            },
            "Loom": {
                "url": "https://www.loom.com",
                "description": "Ekran kaydetme ve video mesajlar oluşturmanıza olanak tanıyan bir araç."
            },
            "ClickUp": {
                "url": "https://clickup.com",
                "description": "Proje yönetimi ve görev takibi için güçlü ve çok yönlü bir araç."
            },
            "Toggl Track": {
                "url": "https://toggl.com/track",
                "description": "Zaman takip aracı, özellikle projeler ve işler için kullanılır."
            },
            "QuillBot": {
                "url": "https://quillbot.com",
                "description": "Metin yeniden yazma ve dilbilgisi düzeltme aracı."
            },
            "Reedsy": {
                "url": "https://reedsy.com",
                "description": "Yazarlar için editörlük ve yayıncılık hizmetleri sunan bir platform."
            },
            "Khan Academy": {
                "url": "https://www.khanacademy.org",
                "description": "Ücretsiz eğitim kaynakları ve dersler sunan bir çevrimiçi eğitim platformu."
            },
            "Codecademy": {
                "url": "https://www.codecademy.com",
                "description": "Programlama dilleri öğrenmenizi sağlayan interaktif bir eğitim platformu."
            },
            "edX": {
                "url": "https://www.edx.org",
                "description": "Üniversite seviyesinde çevrimiçi kurslar sunan bir eğitim platformu."
            },
            "Udemy": {
                "url": "https://www.udemy.com",
                "description": "Geniş bir kurs yelpazesi sunan popüler bir çevrimiçi eğitim platformu."
            },
            "Coursera": {
                "url": "https://www.coursera.org",
                "description": "Dünyanın en iyi üniversitelerinden çevrimiçi kurslar ve sertifikalar sunan platform."
            },
            "Treehouse": {
                "url": "https://teamtreehouse.com",
                "description": "Web geliştirme, tasarım ve programlama dillerini öğrenmeye yönelik kurslar sunan bir platform."
            },
            "Skillshare": {
                "url": "https://www.skillshare.com",
                "description": "Çeşitli konularda yaratıcı kurslar sunan bir eğitim platformu."
            },
            "YaleCourses": {
                "url": "https://oyc.yale.edu",
                "description": "Yale Üniversitesi'nin ücretsiz çevrimiçi dersleri."
            },
            "Google Scholar": {
                "url": "https://scholar.google.com",
                "description": "Akademik makaleleri ve araştırmaları bulmanızı sağlayan bir arama motoru."
            },
            "HackerRank": {
                "url": "https://www.hackerrank.com",
                "description": "Yazılım geliştiricilerin yeteneklerini test etmeleri ve geliştirmeleri için bir platform."
            },
            "FreeCodeCamp": {
                "url": "https://www.freecodecamp.org",
                "description": "Ücretsiz programlama dersleri ve projeleri sunan bir platform."
            },
            "Mozilla Developer Network": {
                "url": "https://developer.mozilla.org",
                "description": "Web geliştirme ile ilgili kapsamlı dokümantasyon ve kaynaklar."
            },
            "W3Schools": {
                "url": "https://www.w3schools.com",
                "description": "Web teknolojileri hakkında ücretsiz eğitim kaynakları sunan bir site."
            },
            "Figma": {
                "url": "https://www.figma.com",
                "description": "Tasarımcılar için işbirlikçi bir arayüz tasarım aracı."
            },
            "Adobe XD": {
                "url": "https://www.adobe.com/products/xd.html",
                "description": "Kullanıcı deneyimi ve arayüz tasarımı için kullanılan bir platform."
            },
            "Piktochart": {
                "url": "https://piktochart.com",
                "description": "Görsel içerik oluşturmanıza yardımcı olan bir infografik ve sunum aracı."
            },
            "Visme": {
                "url": "https://www.visme.co",
                "description": "Sunumlar ve infografikler oluşturmanıza yardımcı olan bir platform."
            },
            "SurveyMonkey": {
                "url": "https://www.surveymonkey.com",
                "description": "Anket oluşturma ve veri toplama aracı."
            },
            "Mailchimp": {
                "url": "https://mailchimp.com",
                "description": "E-posta pazarlama ve otomasyon aracı."
            },
            "Airtable": {
                "url": "https://airtable.com",
                "description": "Veri tabanı ve tablo oluşturma aracı, işbirliği ve projelerinizi düzenlemenize yardımcı olur."
            },
            "Miro": {
                "url": "https://miro.com",
                "description": "Takım çalışması için dijital beyaz tahta ve işbirliği araçları sunan bir platform."
            }
        }
    }
    # Ana menüyü görüntüle
    category_choice = display_menu(bookmarks.keys(), "Ana Menü")
    if category_choice == -1:
        return

    selected_category = list(bookmarks.keys())[category_choice]

    # Seçilen kategorideki siteleri görüntüle
    site_choice = display_sites(bookmarks, selected_category)
    if site_choice == -1:
        return

    selected_site = list(bookmarks[selected_category].items())[site_choice]
    webbrowser.open(selected_site[1]["url"])

if __name__ == "__main__":
    main()
