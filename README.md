# Maqolalar Blog — CBV Uy Vazifasi (loyiha skeleti)

Bu — "Django CBV — Uy vazifasi" uchun **tayyor loyiha skeleti**. Sozlamalar
(`settings.py`, `urls.py`, papka tuzilishi) allaqachon yozilgan va ishlaydi.
Vazifaning **asosiy, baholanadigan qismlari** (Maqola modeli, CBV klasslari,
shablonlardagi loop'lar) atayin **TODO** qilib qoldirilgan — chunki vazifa
shartiga ko'ra siz buni o'zingiz tushunib yozishingiz kerak:

> ⚠️ "Namunalardan nusxa ko'chirmang! Ulardagi usulni tushunib, o'z
> modelingizdagi boshqa maydonlarga moslang. Aynan ko'chirilgan ish qabul
> qilinmaydi." — vazifa hujjatidan

Shu sababli bu loyihada hujjatdagi **"Tadbir"** namunasi yo'q. O'rniga, usulni
tushunish uchun butunlay uchinchi, kichik bir misol — **"Kitob"** — har bir
faylda izoh (comment) sifatida berilgan. Siz shu misolni o'qib, mantiqni
tushunib, **Maqola** modeliga moslab yozishingiz kerak.

---

## 1. Papka tuzilishi

```
maqola_blog/
├── manage.py
├── requirements.txt
├── maqola_blog/            ← loyiha sozlamalari (TAYYOR, tegmang)
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── blog/                   ← sizning ilovangiz
    ├── models.py           ← TODO: Maqola modeli
    ├── admin.py            ← TODO: admin.site.register
    ├── views.py            ← TODO: ListView, DetailView, get_queryset, get_context_data
    ├── urls.py             ← TODO: detail uchun path
    ├── migrations/         ← bo'sh (siz makemigrations qilganda to'ladi)
    └── templates/
        ├── base.html              ← TAYYOR (umumiy qatlam/layout)
        └── blog/
            ├── about.html         ← TAYYOR
            ├── royxat.html        ← TODO: for-loop
            └── detail.html        ← TODO: maydonlarni chiqarish
```

---

## 2. O'rnatish va ishga tushirish

```bash
# 1) Virtual muhit (tavsiya etiladi)
python -m venv venv
source venv/bin/activate      # Windows: venv\Scripts\activate

# 2) Kerakli paketni o'rnatish
pip install -r requirements.txt

# 3) Maqola modelini yozib bo'lgach (3-bandga qarang):
python manage.py makemigrations
python manage.py migrate

# 4) Admin uchun foydalanuvchi yaratish
python manage.py createsuperuser

# 5) Serverni ishga tushirish
python manage.py runserver
```

Keyin brauzerda: `http://127.0.0.1:8000/` (ro'yxat), `/about/` (biz haqimizda),
`/admin/` (admin panel — shu yerdan bir nechta maqola qo'shing).

---

## 3. Bajarishingiz kerak bo'lgan TODO'lar (vazifa bandlariga mos)

| Band | Fayl | Nima qilish kerak |
|---|---|---|
| 1 | `blog/models.py` | `Maqola` modeliga 6 ta maydonni qo'shing (jadval faylda izoh sifatida bor) |
| 2.1 | `blog/views.py` | `MaqolaList(ListView)` — `model`, `template_name`, `context_object_name` |
| 2.2 | `blog/views.py`, `blog/urls.py` | `MaqolaDetail(DetailView)` + `<int:pk>` path |
| 2.3 | — | `BizHaqimizda` allaqachon tayyor |
| 2.4 | — | `EskiBlog` allaqachon tayyor |
| 2.5 | `blog/views.py` | `MaqolaList.get_context_data()` — `'jami'` va `'sarlavha'` qo'shish, `super()` chaqirish |
| 2.6 | `blog/views.py` | `MaqolaList.get_queryset()` — `chop_etilgan=True` filtri + `-sana` tartib |
| 2.7 | `blog/templates/blog/royxat.html`, `detail.html` | for-loop va maydonlarni chiqarish, admin orqali qo'shilgan maqolalarni ko'rsatish |
| 2.8 | (alohida matn/README) | FBV vs CBV haqida 2–3 jumlali o'z fikringizni yozing — bu band sizning shaxsiy tushunchangizni tekshiradi, shuning uchun bu yerda javob berilmagan |

Bonus (ixtiyoriy, +3 balldan): `paginate_by`, `?q=` bo'yicha qidiruv,
`DetailView`da `korishlar`ni +1 oshirish — bularning hech biri bu loyihada
yozilmagan, xohlasangiz o'zingiz qo'shing.

---

## 4. Misol — "Kitob" modeli asosida (faqat tushunish uchun)

Har bir Python faylida ushbu misol izoh (comment) sifatida ham mavjud.
Mana shu naqshni (pattern) o'qib, xuddi shunday — lekin **Maqola** maydonlari
bilan — yozing:

```python
# models.py
class Kitob(models.Model):
    nomi = models.CharField(max_length=150)
    muqova_rangi = models.CharField(max_length=50)
    sahifalar_soni = models.PositiveIntegerField(default=0)
    nashr_qilingan = models.BooleanField(default=False)
    qoshilgan_sana = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nomi


# views.py
class KitobList(ListView):
    model = Kitob
    template_name = 'blog/kitob_royxat.html'
    context_object_name = 'kitoblar'

    def get_queryset(self):
        return Kitob.objects.filter(
            nashr_qilingan=True
        ).order_by('-qoshilgan_sana')

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = Kitob.objects.count()
        context['sarlavha'] = 'Barcha kitoblar'
        return context


class KitobDetail(DetailView):
    model = Kitob
    template_name = 'blog/kitob_detail.html'
    context_object_name = 'kitob'
```

```html
<!-- royxat.html -->
<ul>
  {% for k in kitoblar %}
    <li>
      <a href="{% url 'kitob_detail' k.pk %}">{{ k.nomi }}</a>
      — {{ k.sahifalar_soni }} bet
    </li>
  {% endfor %}
</ul>
```

**Diqqat:** `Kitob` — sizning vazifangiz emas, faqat naqshni ko'rsatish uchun.
Haqiqiy ishingizda `Maqola`, `sarlavha`, `muallif`, `chop_etilgan` va boshqa
o'z maydonlaringiz bo'lishi kerak.

---

## 5. Topshirishdan oldin tekshirish ro'yxati

- [ ] `Maqola` modeli yozilgan, `makemigrations` + `migrate` qilingan
- [ ] Admin orqali bir nechta maqola qo'shilgan (ba'zilari chop etilgan, ba'zilari yo'q)
- [ ] `ListView` ro'yxatni, `DetailView` bitta maqolani to'liq ko'rsatadi
- [ ] Ro'yxatdagi sarlavhalar detal sahifaga link bo'lib turadi
- [ ] `/about/` sahifasi ishlaydi
- [ ] `/eski-blog/` ro'yxat sahifasiga yo'naltiradi
- [ ] `get_context_data()` ichida `super()` chaqirilgan, `'jami'` va `'sarlavha'` chiqib turadi
- [ ] Ro'yxatda faqat `chop_etilgan=True` maqolalar, eng yangisidan boshlab ko'rinadi
- [ ] Barcha view'lar `urls.py`da `.as_view()` bilan ulangan
- [ ] Kodda "Tadbir" yoki "Kitob" nomlari/maydonlari yo'q — hammasi `Maqola`ga moslangan
- [ ] FBV vs CBV haqida 2–3 jumlalik o'z izohingiz tayyor
- [ ] 3 ta skrinshot tayyor: ro'yxat, detal, "Biz haqimizda"

## 6. Baholash (qisqacha, 100 ball + 12 bonus)

Model+ListView (20), DetailView (15), TemplateView+RedirectView (20),
`get_context_data` (15), `get_queryset` (15), URL'lar va shablonlar (15),
bonuslar (+3 dan). Aniq mezonlar — asl vazifa hujjatida.

---

**Eslatma:** Bu skelet faqat boshlanishni osonlashtirish uchun. Asosiy
o'rganish — `models.py`, `views.py`, `urls.py` va shablonlardagi TODO'larni
o'zingiz, tushunib to'ldirishingizda. Omad!
