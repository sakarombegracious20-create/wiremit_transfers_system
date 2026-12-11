from rest_framework import serializers
from transfers.models import Customer, Recipient,Transfer,Status



class TransferDetailSerializer(serializers.ModelSerializer):
    customer = serializers.CharField(source="customer.full_name",read_only=True )
    recipient = serializers.CharField(source="recipient.full_name",  read_only=True )

    class Meta:
        model = Transfer
        fields=[
            'id','customer','recipient','amount','fee','total','status','created_at'
        ]
        read_only_fields = fields
