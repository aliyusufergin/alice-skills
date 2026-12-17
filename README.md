# Alice Skills · Codex

[alice-skills 0.4.7](https://github.com/aliyusufergin/alice-skills/tree/831f552ffa8fa344bc6586269310a3b95704f1e7) eklentisinin Codex portu. Bir fikri netleştirir, kararları kaydeder ve sonraki oturumda doğrulanmış bir adımdan devam eder. Küçük bir iş için tüm akışı izlemek gerekmez.

## Kurulum

Codex CLI 0.178.0 ile denendi. Terminalde çalıştırın.

```sh
codex plugin marketplace add aliyusufergin/alice-skills --ref codex
codex plugin add alice-skills@alice-skills
```

Codex sürümü [`codex` dalında](https://github.com/aliyusufergin/alice-skills/tree/codex), Claude Code sürümü [`main` dalında](https://github.com/aliyusufergin/alice-skills/tree/main) yer alır. Yerel kurulum için ilk komutta depo adı ve `--ref codex` yerine indirdiğiniz Codex dizininin yolunu kullanın.

Yeni bir Codex oturumu açın. `$` menüsünden `alice-skills:ask-alice` becerisini seçip “Bu projede hangi adımdan başlamalıyız?” diye sorun. Sıkıştırma hatırlatması için `/hooks` ekranından komutu inceleyip güvenilir olarak işaretleyin. [Codex kanca belgeleri](https://learn.chatgpt.com/docs/hooks) izinleri ve desteklenen olayları açıklıyor.

[Codex kataloğu](.agents/plugins/marketplace.json) tek bir [eklenti paketine](plugins/alice-skills/) işaret eder. [Eklenti manifesti](plugins/alice-skills/.codex-plugin/plugin.json) becerileri ve sıkıştırma kancasını tanımlar.

Kaldırmak için aşağıdaki komutları çalıştırın. Projelerdeki çalışma kayıtları yerinde kalır.

```sh
codex plugin remove alice-skills@alice-skills
codex plugin marketplace remove alice-skills
```

## Kullanım

| Beceri | Ne zaman kullanılır? |
| --- | --- |
| `$alice-skills:clarify` | “Aile harcamalarımızı takip etmek istiyorum.” Hedefi ve sonucu değiştirecek kararları netleştirir. |
| `$alice-skills:survey` | Yaklaşımları, güncel kaynakları ve olası sorunları araştırır. |
| `$alice-skills:spec` | Birden çok oturuma yayılacak işin hedefini, kapsamını ve kabul ölçütlerini yazar. Yalnızca siz başlatırsınız. |
| `$alice-skills:step` | Onaylanmış işin kaydını okur, mevcut durumu doğrular, ilerler ve sıradaki adımı kaydeder. |
| `$alice-skills:steer` | Yeni bir isteğin kapsamı nasıl değiştirdiğini belirler ve planı günceller. |
| `$alice-skills:ask-alice` | Akışı ve bir sonraki adımı açıklar. |
| `$alice-skills:delegate` | Diğer becerilerin kullandığı yardımcıdır. Görev paylaşımını ve dış sağlayıcı izinlerini yönetir. |

Örneğin `$alice-skills:spec` seçip “Banka CSV dosyalarından aylık kategori toplamlarını veren çevrimdışı bir araç istiyorum” yazın. Taslağı inceleyip onaylayın. Sonraki oturumda `$alice-skills:step` ile veya “Devam et” diyerek çalışmayı sürdürebilirsiniz. Birden çok açık iş varsa adını belirtin.

## Oturumlar arasında neler kalır?

Beceriler sizin dilinizde konuşur ve kaynak eklentideki gibi kayıtları İngilizce tutar. Önceden oluşturduğunuz `.work/` dosyalarını aynı projede kullanabilirsiniz.

- `.work/<iş>/` altında `spec.md` anlaşmayı, `next.md` son durumu ve öneriyi, `journal.md` kararları, `done.md` tamamlananları tutar. Araştırma varsa `survey.md` aynı dizine yazılır. İş bittiğinde o işe ait `next.md` kaldırılır.
- `.work/knowledge.md` proje bilgilerini, kontrol yöntemlerini ve izinleri saklar. 400 kelimeyi aşınca yalnızca bazı işler için gereken ayrıntılar ayrı dosyalara taşınır. Beceriler, proje talimatlarına bu dosyayı okuma yönergesi ekler. Mevcut `AGENTS.md` veya etkin `AGENTS.override.md` korunur.
- `.work/setup.md` proje dışındaki kurulumları ve geri alma yollarını, `.work/parked.md` sonraya bırakılan fikirleri tutar.

**Git ve gizlilik.** `step` proje kuralları ve izinler elverdiğinde değişikliklerle kayıtları birlikte yerel olarak commit eder. Otomatik push yapmaz. Kayıtlar kişisel bilgi içerebilir. Herkese açık projelerde ilk kullanımdan önce `/.work/` dizinini Git dışında tutun. Daha önce izlenen dosyalar için geçmişi ayrıca kontrol edin. Git'in yok saydığı kayıtlar yalnızca kendi ayrı depoları varsa orada commit edilir.

## Codex'e uyarlanan davranışlar

- `spec` otomatik beceri seçiminin dışında tutulur. Onay gelene kadar `next.md` bekleme durumunu korur. `delegate` Codex'in beceri listesinde de görünür.
- [Sıkıştırma kancası](plugins/alice-skills/hooks/compact.py) Python 3 kullanır. Codex'in `PreCompact` olayı özete talimat eklemediği için `step` güncel bilgiyi kayıtta tutar. `SessionStart` olayında kaynak `compact` ise ve açık iş varsa kanca kaydı yeniden okumayı hatırlatır. Kayıtların içeriğini veya klasör adlarını talimat olarak eklemez. Kanca kapalıyken de `step` aynı kayıtları okuyabilir.
- Dönüm noktalarında ve işin sonunda bağımsız kontrol için geçici kopyada salt okunur `codex exec` kullanılır. Git ve Python 3 gerektiren kopyalama aracı, kayıtlardan yalnız ilgili `spec.md` dosyasını dahil eder. Ayrı bir Codex çağrısı kotanızı kullanır. Çalıştırılamazsa izinli bir alt ajan, o da yoksa açıkça belirtilen bir öz denetim kullanılır.
- Harici seçenekler Anthropic Claude Code ve Google Antigravity CLI'dır. Her ikisi de isteğe bağlıdır. İlgili sağlayıcıya kod gönderilmesi için projeye ve kullanım amacına özgü izniniz gerekir. Yalnızca kontrol izni uygulama yetkisi vermez. Başka bir ortamda Codex için verilmiş izin Claude Code'a aktarılmaz. [Komutlar ve sınırlar](plugins/alice-skills/skills/delegate/references/agents.md) eklentinin içindedir.

## Geliştirme ve doğrulama

Kaynak depoda Python 3, Git ve Codex CLI ile çalıştırın.

```sh
python3 -m unittest discover -s tests -v
python3 evals/run.py step-stale-handover
```

İlk komut geçici Codex dizinlerinde kurulumu, beceri kayıtlarını, `spec` görünürlüğünü, kancayı, inceleme kopyasını ve dokuz senaryonun başlangıç durumunu sınar. Codex CLI yoksa kurulum testi atlanır. İkinci komut seçilen senaryoyu geçici bir Git deposunda hazırlar, Türkçe isteği ve değerlendirme ölçütlerini gösterir.

[Senaryolardan](evals/cases.json) birini kurulu eklentiyle çalıştırmak için `--run`, karşılaştırma için `--run --baseline` ekleyin. Bunlar gerçek Codex çağrılarıdır ve kota kullanır. Çıktıyı ve proje dosyalarını senaryonun ölçütleriyle karşılaştırın. İşiniz bitince ekrana yazılan geçici proje dizinini ve yanındaki yanıt dosyasını kaldırabilirsiniz.

[MIT lisansı](LICENSE) · aliyusufergin
