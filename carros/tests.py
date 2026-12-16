from django.test import TestCase
from django.urls import reverse


class ContatoRedirectTests(TestCase):
    def post_contato(self, referer):
        data = {
            "nome": "Cliente Teste",
            "telefone": "(71) 99999-9999",
            "email": "cliente@example.com",
            "mensagem": "Gostaria de saber mais.",
            "carro": "",
        }
        return self.client.post(
            reverse("contato"),
            data,
            HTTP_REFERER=referer,
        )

    def test_rejeita_referer_externo(self):
        response = self.post_contato("https://attacker.example/phishing")

        self.assertRedirects(
            response,
            reverse("lista"),
            fetch_redirect_response=False,
        )

    def test_aceita_referer_da_mesma_origem(self):
        referer = "http://testserver/carro/1/"

        response = self.post_contato(referer)

        self.assertRedirects(
            response,
            referer,
            fetch_redirect_response=False,
        )
