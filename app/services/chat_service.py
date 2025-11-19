from app.models.chat_models import ChatRequest, ChatResponse

class ChatService:
    def handle_message(self, request: ChatRequest) -> ChatResponse:
        reply_text = f"You said: {request.message}"
        return ChatResponse(reply=reply_text)
