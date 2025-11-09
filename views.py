from rest_framework.views import APIView
from rest_framework.response import Response
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync

class SendNotification(APIView):
    def post(self, request):
        message = request.data.get("message")
        layer = get_channel_layer()
        async_to_sync(layer.group_send)(
            "notify_group",
            {"type": "send_message", "message": message}
        )
        return Response({"status": "sent"})
