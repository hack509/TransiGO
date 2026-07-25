from django.views.generic import TemplateView


class ComingSoonView(TemplateView):
    """Placeholder for auth screens, built out in the next phase."""

    template_name = 'pages/coming_soon.html'
    page_title = ''
    page_description = ''

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['page_title'] = self.page_title
        context['page_description'] = self.page_description
        return context


class LoginComingSoonView(ComingSoonView):
    page_title = 'Connexion'
    page_description = (
        "L'espace de connexion arrive très bientôt. "
        "Revenez sous peu pour accéder à votre compte TransiGo."
    )


class RegisterComingSoonView(ComingSoonView):
    page_title = 'Inscription'
    page_description = (
        "La création de compte arrive très bientôt. "
        "Laissez-nous vos coordonnées via la page Contact pour être averti·e du lancement."
    )
