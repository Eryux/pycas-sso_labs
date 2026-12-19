from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from pycas_sso.apps.rest_framework.authentication import CASProxyTicketAuthentication


class SessionView(APIView):

    authentication_classes = [SessionAuthentication]

    permission_classes = [IsAuthenticated]

    def get(self, request):
        content = { 'user': str(request.user) }
        return Response(content)

    
class ProxyTicketView(APIView):

    authentication_classes = [CASProxyTicketAuthentication]

    permission_classes = [IsAuthenticated]

    def get(self, request):
        content = { 'user': str(request.user) }
        return Response(content)