from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework import viewsets, status
from rest_framework.decorators import action
from django.db import transaction,connection
from django.db.utils import DatabaseError
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import Transfer, Customer, Recipient,Status
from .serializers import TransferCreateSerializer,TransferDetailSerializer
from .services import calculate_fee
from rest_framework import viewsets, status
from rest_framework.response import Response
from .serializers import ( TransferCreateSerializer,  TransferDetailSerializer)
from .services import calculate_fee

class TransferViewSet(viewsets.ModelViewSet):

    queryset = Transfer.objects.all()
    # serializer_class = TransferDetailSerializer
    serializer_class = TransferCreateSerializer
    

    def create(self, request, *args, **kwargs):
        # serializer_class = TransferCreateSerializer
        # 1. Validate incoming request data
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # 2. Retrieve validated data
        validated_data = serializer.validated_data

        customer = validated_data["customer"]
        recipient = validated_data["recipient"]
        amount = validated_data["amount"]

        # 3. Calculate the transfer fee
        fee = calculate_fee(amount)

        # 4. Calculate the total payable amount
        total = amount + fee

        # 5. Save the transfer in the database
        with  transaction.atomic():
            transfer = Transfer.objects.create(
                customer=customer,
                recipient=recipient,
                amount=amount,
                fee=fee,
                total=total,
                status=Status.PENDING
            )

        # 6. Serialize the saved transfer
        response_serializer = TransferDetailSerializer(transfer)

        # 7. Return HTTP 201 Created
        return Response(
            response_serializer.data,
            status=status.HTTP_201_CREATED
        )
        
        
    @action(detail=True, methods=["patch"], url_path="cancel")
    def cancel(self, request, pk=None):
            transfer = self.get_object()
            print(transfer)
            print(Transfer.status)
            if transfer.status != Status.PENDING:
                return Response(
                    {"error": "Only pending transfers can be cancelled."},
                    status=status.HTTP_409_CONFLICT
                )

            transfer.status = Status.CANCELLED
            transfer.save(update_fields=["status"])

            response_serializer = TransferDetailSerializer(transfer)

            return Response(
                response_serializer.data,
                status=status.HTTP_200_OK
            )

class CustomerTransfersView(APIView):

    def get(self, request, customer_id):

        customer = get_object_or_404(
            Customer,
            id=customer_id
        )

        transfers = Transfer.objects.filter(
            customer=customer
        ).select_related(
            "customer",
            "recipient"
        ).order_by("-created_at")

        transfer_status = request.query_params.get("status")

        if transfer_status:
            valid_statuses = Transfer.Status.values

            if transfer_status not in valid_statuses:
                return Response(
                    {"error": "Invalid transfer status."},
                    status=status.HTTP_400_BAD_REQUEST
                )

            transfers = transfers.filter(status=transfer_status)

        serializer = TransferDetailSerializer(
            transfers,
            many=True
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        ) 
        

class HealthCheckView(APIView):

    def get(self, request):

        try:
            connection.ensure_connection()

            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()

            return Response(
                {
                    "status": "healthy",
                    "database": "connected"
                },
                status=status.HTTP_200_OK
            )

        except DatabaseError:
            return Response(
                {
                    "status": "unhealthy",
                    "database": "disconnected"
                },
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )


                   

