from django.test import TestCase
from django.test import TestCase
from rest_framework.test import APIClient
from rest_framework import status as http_status
from transfers.models import Customer, Recipient, Transfer
from decimal import Decimal
from transfers.services import calculate_fee

class CalculateFeeTests(TestCase):
    """Tests for the Wiremit transfer fee calculation."""

    def test_fee_for_10_dollars(self):
        self.assertEqual(
            calculate_fee(Decimal("10.00")),
            Decimal("2.00")
        )

    def test_fee_for_50_dollars(self):
        self.assertEqual(
            calculate_fee(Decimal("50.00")),
            Decimal("2.00")
        )

    def test_fee_for_66_67_dollars(self):
        self.assertEqual(
            calculate_fee(Decimal("66.67")),
            Decimal("2.00")
        )

    def test_fee_for_100_dollars(self):
        self.assertEqual(
            calculate_fee(Decimal("100.00")),
            Decimal("3.00")
        )

    def test_fee_for_1000_dollars(self):
        self.assertEqual(
            calculate_fee(Decimal("1000.00")),
            Decimal("30.00")
        )


class TransferAPITests(TestCase):

    def setUp(self):
        self.client = APIClient()

        self.customer = Customer.objects.create(
            full_name="Test Customer",
            account_number="TEST-CUST-001"
        )

        self.other_customer = Customer.objects.create(
            full_name="Other Customer",
            account_number="TEST-CUST-002"
        )

        self.recipient = Recipient.objects.create(
            customer=self.customer,
            full_name="Test Recipient",
            account_number="TEST-REC-001"
        )

        self.other_recipient = Recipient.objects.create(
            customer=self.other_customer,
            full_name="Other Recipient",
            account_number="TEST-REC-002"
        )

    def test_create_transfer_successfully(self):
        response = self.client.post(
            "/transfers/",
            {
                "customer_id": self.customer.id,
                "recipient_id": self.recipient.id,
                "amount": "100.00"
            },
            format="json"
        )

        self.assertEqual(response.status_code, http_status.HTTP_201_CREATED)
        self.assertEqual(response.data["fee"], "3.00")
        self.assertEqual(response.data["total"], "103.00")
        self.assertEqual(response.data["status"], "PENDING")

    def test_reject_invalid_transfer_amount(self):
        response = self.client.post(
            "/transfers/",
            {
                "customer_id": self.customer.id,
                "recipient_id": self.recipient.id,
                "amount": "5.00"
            },
            format="json"
        )

        self.assertEqual(response.status_code, http_status.HTTP_400_BAD_REQUEST)

    def test_reject_recipient_from_another_customer(self):
        response = self.client.post(
            "/transfers/",
            {
                "customer_id": self.customer.id,
                "recipient_id": self.other_recipient.id,
                "amount": "100.00"
            },
            format="json"
        )

        self.assertEqual(response.status_code, http_status.HTTP_400_BAD_REQUEST)

    def test_cancel_pending_transfer(self):
        transfer = Transfer.objects.create(
            customer=self.customer,
            recipient=self.recipient,
            amount=Decimal("100.00"),
            fee=Decimal("3.00"),
            total=Decimal("103.00"),
            status=Transfer.Status.PENDING
        )

        response = self.client.patch(
            f"/transfers/{transfer.id}/cancel/"
        )

        self.assertEqual(response.status_code, http_status.HTTP_200_OK)
        self.assertEqual(response.data["status"], "CANCELLED")

    def test_cannot_cancel_paid_transfer(self):
        transfer = Transfer.objects.create(
            customer=self.customer,
            recipient=self.recipient,
            amount=Decimal("100.00"),
            fee=Decimal("3.00"),
            total=Decimal("103.00"),
            status=Transfer.Status.PAID
        )

        response = self.client.patch(
            f"/transfers/{transfer.id}/cancel/"
        )

        self.assertEqual(response.status_code, http_status.HTTP_409_CONFLICT)

    def test_health_endpoint(self):
        response = self.client.get("/health/")

        self.assertEqual(response.status_code, http_status.HTTP_200_OK)
        self.assertEqual(response.data["database"], "connected")

    def test_customer_transfer_history(self):
        Transfer.objects.create(
            customer=self.customer,
            recipient=self.recipient,
            amount=Decimal("100.00"),
            fee=Decimal("3.00"),
            total=Decimal("103.00"),
            status=Transfer.Status.PAID
        )

        response = self.client.get(
            f"/customers/{self.customer.id}/transfers/?status=PAID"
        )

        self.assertEqual(response.status_code, http_status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]["status"], "PAID")
        
