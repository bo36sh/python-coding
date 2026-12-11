# Unit tests check that the hotel booking rules and API response handling work correctly.
# Run the tests with: python -m unittest -v

import unittest
from unittest.mock import Mock, patch
import requests

from main import Hotel, ExchangeRateAPI


class TestHotelBookingSystem(unittest.TestCase):
    # Start each test with fresh hotel data.
    def setUp(self):
        self.hotel = Hotel()

    def test_rooms_are_available_at_start(self):
        self.assertEqual(len(self.hotel.get_available_rooms()), 8)

    def test_make_booking(self):
        booking = self.hotel.make_booking(
            "101", "Test Customer", "07123456789", "15/12/2026", "2"
        )
        self.assertEqual(booking.total_bill, 110)
        self.assertFalse(booking.room.available)
        self.assertEqual(booking.status, "Confirmed")

    def test_double_booking_is_rejected(self):
        self.hotel.make_booking(
            "101", "First Customer", "07123456789", "15/12/2026", "1"
        )
        with self.assertRaises(ValueError):
            self.hotel.make_booking(
                "101", "Second Customer", "07111111111", "16/12/2026", "1"
            )

    def test_invalid_nights_are_rejected(self):
        with self.assertRaises(ValueError):
            self.hotel.make_booking(
                "101", "Test Customer", "07123456789", "15/12/2026", "0"
            )

    def test_impossible_calendar_date_is_rejected(self):
        with self.assertRaises(ValueError):
            self.hotel.make_booking(
                "101", "Test Customer", "07123456789", "31/02/2027", "1"
            )

    def test_cancel_booking(self):
        booking = self.hotel.make_booking(
            "101", "Test Customer", "07123456789", "15/12/2026", "1"
        )
        self.hotel.cancel_booking(booking.booking_id)
        self.assertTrue(booking.room.available)
        self.assertEqual(booking.status, "Cancelled")
        self.assertEqual(len(self.hotel.get_current_bookings()), 0)

    def test_cancel_missing_booking(self):
        with self.assertRaises(ValueError):
            self.hotel.cancel_booking(999)


class TestExchangeRateAPI(unittest.TestCase):
    # Test API JSON handling without relying on an internet connection.
    @patch("main.requests.get")
    def test_get_gbp_rates_returns_json(self, mock_get):
        mock_response = Mock()
        mock_response.json.return_value = {
            "base": "GBP",
            "date": "2026-12-10",
            "rates": {"EUR": 1.15, "USD": 1.28}
        }
        mock_response.raise_for_status.return_value = None
        mock_get.return_value = mock_response

        result = ExchangeRateAPI().get_gbp_rates()

        self.assertEqual(result["base"], "GBP")
        self.assertEqual(result["rates"]["USD"], 1.28)
        mock_get.assert_called_once()

    @patch("main.requests.get")
    def test_api_connection_error_is_raised(self, mock_get):
        mock_get.side_effect = requests.ConnectionError("No internet")

        with self.assertRaises(requests.ConnectionError):
            ExchangeRateAPI().get_gbp_rates()


if __name__ == "__main__":
    unittest.main()
