from django.views.generic import ListView, DetailView, TemplateView, RedirectView
from .models import Maqola


# 2.1 va 2.5, 2.6 — Ro'yxat sahifasi
class MaqolaList(ListView):
    model = Maqola
    template_name = 'maqolalar/royxat.html'
    context_object_name = 'maqolalar'
    paginate_by = 5  # Bonus: sahifalash

    # 2.6 — faqat chop etilgan maqolalar, eng yangisidan boshlab
    def get_queryset(self):
        queryset = Maqola.objects.filter(chop_etilgan=True).order_by('-sana')

        # Bonus: qidiruv — ?q=... bo'yicha sarlavhadan qidirish
        q = self.request.GET.get('q')
        if q:
            queryset = queryset.filter(sarlavha__icontains=q)

        return queryset

    # 2.5 — jami maqolalar soni va sahifa sarlavhasi
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['jami'] = Maqola.objects.filter(chop_etilgan=True).count()
        context['sarlavha'] = 'Barcha maqolalar'
        return context


# 2.2 — Bitta maqolaning to'liq matni
class MaqolaDetail(DetailView):
    model = Maqola
    template_name = 'maqolalar/detail.html'
    context_object_name = 'maqola'

    # Bonus: maqola ochilganda korishlar sonini +1 oshirish
    def get_object(self, queryset=None):
        obj = super().get_object(queryset=queryset)
        obj.korishlar += 1
        obj.save(update_fields=['korishlar'])
        return obj


# 2.3 — Statik "Biz haqimizda" sahifasi
class BizHaqimizda(TemplateView):
    template_name = 'maqolalar/about.html'


# 2.4 — /eski-blog/ manzilini ro'yxat sahifasiga yo'naltirish
class EskiBlog(RedirectView):
    pattern_name = 'royxat'
