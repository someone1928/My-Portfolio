from django.views.generic import FormView, TemplateView
from django.contrib import messages
from django.urls import reverse_lazy
from django.core.mail import send_mail
from django.conf import settings
from .forms import ContactForm


class ContactView(FormView):
    """Contact form view."""
    template_name = 'contact/contact.html'
    form_class = ContactForm
    success_url = reverse_lazy('contact:contact')
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['faqs'] = [
            {
                'question': 'Do you collaborate on projects?',
                'answer': 'Yes. I enjoy collaborating on cybersecurity, AI, automation, and open-source projects.'
            },
            {
                'question': 'Can I use your writeups?',
                'answer': 'Absolutely. Please provide proper attribution when sharing my work.'
            },
            {
                'question': 'Do you offer mentoring?',
                'answer': 'I occasionally mentor students interested in cybersecurity and CTFs. Feel free to reach out!'
            },
            {
                'question': 'What is your preferred shell?',
                'answer': 'zsh with Oh My Zsh, but I also work with Bash and PowerShell regularly.'
            },
        ]
        return context
    
    def form_valid(self, form):
        cleaned_data = form.cleaned_data
        subject = f"Portfolio Contact: {cleaned_data['subject']}"
        message = f"""
Name: {cleaned_data['name']}
Email: {cleaned_data['email']}

Message:
{cleaned_data['message']}
        """
        try:
            send_mail(
                subject,
                message,
                settings.DEFAULT_FROM_EMAIL,
                [getattr(settings, 'CONTACT_EMAIL', settings.DEFAULT_FROM_EMAIL)],
                fail_silently=False,
            )
            messages.success(self.request, 'Message sent successfully! I\'ll get back to you soon.')
        except Exception as e:
            messages.error(self.request, 'Failed to send message. Please try again later.')
        return super().form_valid(form)
    
    def form_invalid(self, form):
        messages.error(self.request, 'Please correct the errors below.')
        return super().form_invalid(form)


class ContactSuccessView(TemplateView):
    """Contact success page."""
    template_name = 'contact/success.html'