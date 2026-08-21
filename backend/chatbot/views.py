from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

from .services import ask_gemini


@api_view(['POST'])
def chat(request):

    message = request.data.get('message')

    if not message:
        return Response(
            {
                "error": "Message is required."
            },
            status=status.HTTP_400_BAD_REQUEST
        )

    try:

        answer = ask_gemini(message)

        return Response(
            {
                "message": message,
                "response": answer
            },
            status=status.HTTP_200_OK
        )

    except Exception as e:

        return Response(
            {
                "error": str(e)
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )