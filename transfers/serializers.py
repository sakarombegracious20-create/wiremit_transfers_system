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

class TransferCreateSerializer(serializers.Serializer):
    
    id = serializers.IntegerField(read_only=True)
    customer_id = serializers.PrimaryKeyRelatedField(
        queryset=Customer.objects.all(),
        source="customer"
    )
    recipient_id = serializers.PrimaryKeyRelatedField(
        queryset=Recipient.objects.all(),
        source="recipient"
    )
    amount = serializers.DecimalField(
        max_digits=6,
        decimal_places=2
    )
    fee = serializers.DecimalField(
        max_digits=6,
        decimal_places=2,read_only=True)
    
    total= serializers.DecimalField(
        max_digits=6,
        decimal_places=2,read_only=True)
    
    status=serializers.ChoiceField(choices=Status,default=Status.PENDING)
    created_at=serializers.DateTimeField(read_only=True)
    
    def validate_amount(self, value):
        if value < 10 or value > 1000:
            raise serializers.ValidationError(
                "Transfer amount must be between $10 and $1,000."
            )
            
        return value
    
    def validate(self, attrs):
        customer = attrs["customer"]
        recipient = attrs["recipient"]

        if recipient.customer_id != customer.id:
            raise serializers.ValidationError({
                "recipient_id": "This recipient does not belong to the selected customer."
            })

        return attrs
