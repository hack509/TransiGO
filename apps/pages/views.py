from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.urls import reverse
from django.views.generic import TemplateView
from django.views.generic.edit import FormView

from . import content
from .forms import ContactForm


class HomeView(TemplateView):
    template_name = 'pages/home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['transparent_navbar'] = True
        context['site_stats'] = content.SITE_STATS
        context['comment_ca_marche_steps'] = content.COMMENT_CA_MARCHE_STEPS
        context['services'] = content.SERVICES
        context['why_choose_us'] = content.WHY_CHOOSE_US
        context['testimonials'] = content.TESTIMONIALS
        context['faq_items'] = content.FAQ_ITEMS
        return context


class AboutView(TemplateView):
    template_name = 'pages/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['site_stats'] = content.SITE_STATS
        return context


class PricingView(TemplateView):
    template_name = 'pages/pricing.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['pricing_plans'] = content.PRICING_PLANS
        return context


class ContactView(FormView):
    """Contact form, submitted via HTMX and swapped in place on success."""

    template_name = 'pages/contact.html'
    form_class = ContactForm

    def form_valid(self, form):
        data = form.cleaned_data
        subject_label = dict(ContactForm.SUBJECT_CHOICES).get(data['subject'], data['subject'])
        send_mail(
            subject=f'[TransiGo] {subject_label}',
            message=f"De : {data['full_name']} <{data['email']}>\n\n{data['message']}",
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[settings.CONTACT_EMAIL],
        )
        if self.request.htmx:
            return self._render_fragment('pages/_contact_success.html', {'full_name': data['full_name']})
        messages.success(self.request, f"Merci {data['full_name']}, votre message a bien été envoyé.")
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.request.htmx:
            return self._render_fragment('pages/_contact_form.html', {'form': form})
        return super().form_invalid(form)

    def _render_fragment(self, template_name, extra_context):
        html = render_to_string(template_name, extra_context, request=self.request)
        return HttpResponse(html)

    def get_success_url(self):
        return reverse('pages:contact')
