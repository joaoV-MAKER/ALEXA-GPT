from flask import Flask
from ask_sdk_core.skill_builder import SkillBuilder
from ask_sdk_core.dispatch_components import AbstractRequestHandler
from ask_sdk_core.utils import is_request_type, is_intent_name
from flask_ask_sdk.skill_adapter import SkillAdapter

from assistant import perguntar


app = Flask(__name__)
sb = SkillBuilder()


def limpar_ssml(texto):
    """Evita erros de fala na Alexa caso o GPT retorne caracteres reservados de XML."""
    return (
        str(texto)
        .replace("&", " e ")
        .replace("<", "")
        .replace(">", "")
        .replace("*", "")
        .replace("#", "")
    )


# ABRIR O JARVIS
class LaunchRequestHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_request_type("LaunchRequest")(handler_input)

    def handle(self, handler_input):
        print("[JARVIS] LaunchRequest recebido!")

        mensagem = "Jarvis online. Pode falar João lindo ."

        return (
            handler_input.response_builder
            .speak(mensagem)
            .ask("")
            .response
        )


# CONVERSAR COM O GPT
class ConversarIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return (
            is_intent_name("ConversarIntent")(handler_input)
            or is_intent_name("HelloWorldIntent")(handler_input)
        )

    def handle(self, handler_input):
        slots = handler_input.request_envelope.request.intent.slots or {}
        slot_texto = slots.get("texto")
        pergunta = slot_texto.value.strip() if (slot_texto and slot_texto.value) else None

        print(f"[JARVIS] Pergunta recebida: {pergunta}")

        # Se veio vazio ou silêncio, encerra sem chamar o GPT e sem insistir
        if not pergunta:
            return (
                handler_input.response_builder
                .set_should_end_session(True)
                .response
            )

        try:
            mensagem = perguntar(pergunta)
            print(f"[JARVIS RESPOSTA GPT]: {mensagem}")
        except Exception as erro:
            print(f"[JARVIS ERRO GPT] {erro}")
            mensagem = "Tive um problema ao consultar o GPT. Tente novamente."

        mensagem = limpar_ssml(mensagem)[:7000]

        # Responde, mantém o microfone aberto por 8s em silêncio (.ask("")) e fecha quieto se você não falar nada
        return (
            handler_input.response_builder
            .speak(mensagem)
            .ask("")
            .response
        )


# AJUDA
class AjudaIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_intent_name("AMAZON.HelpIntent")(handler_input)

    def handle(self, handler_input):
        return (
            handler_input.response_builder
            .speak("Pode fazer qualquer pergunta para mim.")
            .ask("")
            .response
        )


# ENCERRAR
class EncerrarIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return (
            is_intent_name("AMAZON.StopIntent")(handler_input)
            or is_intent_name("AMAZON.CancelIntent")(handler_input)
        )

    def handle(self, handler_input):
        return (
            handler_input.response_builder
            .speak("Até mais.")
            .set_should_end_session(True)
            .response
        )


# COMANDO NÃO RECONHECIDO
class FallbackIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return is_intent_name("AMAZON.FallbackIntent")(handler_input)

    def handle(self, handler_input):
        return (
            handler_input.response_builder
            .speak("Não entendi. Pode repetir?")
            .ask("")
            .response
        )


# DIAGNÓSTICO DE SOLICITAÇÕES NÃO RECONHECIDAS
class DiagnosticoIntentHandler(AbstractRequestHandler):
    def can_handle(self, handler_input):
        return True

    def handle(self, handler_input):
        request = handler_input.request_envelope.request

        tipo = (
            getattr(request, "object_type", None)
            or request.__class__.__name__
        )

        intent = getattr(request, "intent", None)
        nome_intent = getattr(intent, "name", None)

        print(
            f"[JARVIS DIAGNOSTICO] "
            f"Tipo: {tipo} | Intent: {nome_intent}"
        )

        if tipo == "SessionEndedRequest":
            return handler_input.response_builder.response

        return (
            handler_input.response_builder
            .set_should_end_session(True)
            .response
        )


# REGISTRO DOS HANDLERS
sb.add_request_handler(LaunchRequestHandler())
sb.add_request_handler(ConversarIntentHandler())
sb.add_request_handler(AjudaIntentHandler())
sb.add_request_handler(EncerrarIntentHandler())
sb.add_request_handler(FallbackIntentHandler())
sb.add_request_handler(DiagnosticoIntentHandler())


# CONEXÃO COM ALEXA
skill_adapter = SkillAdapter(
    skill=sb.create(),
    skill_id="amzn1.ask.skill.fc59779e-ad19-475d-bbad-2eee4072cbb3",
    app=app
)

skill_adapter.register(app=app, route="/alexa")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)