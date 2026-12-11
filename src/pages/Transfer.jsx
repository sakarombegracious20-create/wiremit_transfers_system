import { useState } from "react";
import { createTransfer } from "../services/api";

export default function Transfer() {
  const [formData, setFormData] = useState({
    customer_account: "",
    recipient_account: "",
    amount: "",
  });

  const [loading, setLoading] = useState(false);
  const [message, setMessage] = useState("");
  const [error, setError] = useState("");

  // Handle input changes
  const handleChange = (e) => {
    setFormData({
      ...formData,
      [e.target.name]: e.target.value,
    });
  };

  // Submit transfer to Django API
  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setMessage("");
    setError("");

    try {
      const transferData = {
        customer_account: formData.customer_account,
        recipient_account: formData.recipient_account,
        amount: Number(formData.amount),
      };

      const response = await createTransfer(transferData);

      console.log("Transfer successful:", response);

      setMessage("Transfer submitted successfully!");

      // Clear form after successful submission
      setFormData({
        customer_account: "",
        recipient_account: "",
        amount: "",
      });

    } catch (err) {
      console.error("Transfer error:", err.response?.data || err);

      const errorData = err.response?.data;

      setError(
        typeof errorData === "string"
          ? errorData
          : errorData?.detail ||
            errorData?.message ||
            "Transfer failed. Please try again."
      );

    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h1 className="text-2xl font-bold text-gray-800">
        Money Transfer
      </h1>

      <p className="text-gray-500 mt-2 mb-8">
        Transfer funds from your account to another account.
      </p>

      <div className="max-w-xl bg-white rounded-xl shadow-sm p-6">

        <form onSubmit={handleSubmit} className="space-y-5">

          {/* Customer Account */}
          <div>
            <label className="block text-sm font-medium mb-2">
              Customer Account
            </label>

            <input
              type="text"
              name="customer_account"
              value={formData.customer_account}
              onChange={handleChange}
              placeholder="Enter customer account"
              required
              className="w-full border rounded-lg p-3 outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          {/* Recipient Account */}
          <div>
            <label className="block text-sm font-medium mb-2">
              Recipient Account
            </label>

            <input
              type="text"
              name="recipient_account"
              value={formData.recipient_account}
              onChange={handleChange}
              placeholder="Enter recipient account"
              required
              className="w-full border rounded-lg p-3 outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          {/* Transfer Amount */}
          <div>
            <label className="block text-sm font-medium mb-2">
              Amount ($)
            </label>

            <input
              type="number"
              name="amount"
              value={formData.amount}
              onChange={handleChange}
              placeholder="0.00"
              min="0.01"
              step="0.01"
              required
              className="w-full border rounded-lg p-3 outline-none focus:ring-2 focus:ring-blue-500"
            />
          </div>

          {/* Success Message */}
          {message && (
            <div className="bg-green-100 text-green-700 p-3 rounded-lg text-sm">
              {message}
            </div>
          )}

          {/* Error Message */}
          {error && (
            <div className="bg-red-100 text-red-700 p-3 rounded-lg text-sm">
              {error}
            </div>
          )}

          {/* Submit Button */}
          <button
            type="submit"
            disabled={loading}
            className="w-full bg-blue-600 text-white py-3 rounded-lg hover:bg-blue-700 disabled:bg-blue-300 disabled:cursor-not-allowed"
          >
            {loading ? "Processing..." : "Continue Transfer"}
          </button>

        </form>
      </div>
    </div>
  );
}