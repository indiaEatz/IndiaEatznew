
import React, { useEffect, useState } from "react";
import { useNavigate, useParams } from "react-router-dom";
import "./order-details.css";

function OrderDetails() {
  const { id } = useParams();
  const navigate = useNavigate();

  const [order, setOrder] = useState(null);

  useEffect(() => {
    const savedOrders = JSON.parse(
      localStorage.getItem("indiaEatzOrders") || "[]"
    );

    const selectedOrder = savedOrders.find(
      (item) => String(item.id) === String(id)
    );

    setOrder(selectedOrder || null);
  }, [id]);

  const formatPrice = (price) =>
    `₹${Number(price || 0).toLocaleString("en-IN")}`;

  const trackingSteps = [
    "Order Placed",
    "Preparing",
    "Out for Delivery",
    "Delivered",
  ];

  if (!order) {
    return (
      <div className="order-details-page">
        <div className="order-not-found">
          <h2>Order Not Found</h2>
          <p>We couldn't find the requested order.</p>

          <button onClick={() => navigate("/order-history")}>
            Back to My Orders
          </button>
        </div>
      </div>
    );
  }

  const currentStep = trackingSteps.findIndex(
    (step) =>
      step.toLowerCase() ===
      String(order.status || "Order Placed").toLowerCase()
  );

  const activeStep = currentStep === -1 ? 0 : currentStep;

  return (
    <div className="order-details-page">

      {/* Page Header */}
      <div className="order-details-header">
        <h1>Order Details</h1>
        <p>Track and view your IndiaEatz order.</p>
      </div>

      {/* Order Information */}
      <div className="order-details-container">

        <div className="details-card">
          <div className="details-top">
            <div>
              <h2>Order #{order.id}</h2>
              <p>Order Date: {order.date}</p>
            </div>

            <span className="details-status">
              {order.status}
            </span>
          </div>

          {/* Customer Information */}
          <div className="details-section">
            <h3>Customer Information</h3>

            <p>
              <strong>Name:</strong>{" "}
              {order.customer?.name || "Not available"}
            </p>

            <p>
              <strong>Mobile:</strong>{" "}
              {order.customer?.phone || "Not available"}
            </p>

            <p>
              <strong>Delivery Address:</strong>{" "}
              {[
                order.customer?.address,
                order.customer?.city,
                order.customer?.pincode,
              ]
                .filter(Boolean)
                .join(", ") || "Not available"}
            </p>
          </div>

          {/* Ordered Products */}
          <div className="details-section">
            <h3>Ordered Products</h3>

            {order.items?.map((item, index) => (
              <div
                className="details-product"
                key={`${order.id}-${item.id}-${index}`}
              >
                <img
                  src={item.image}
                  alt={item.title}
                />

                <div className="details-product-info">
                  <h4>{item.title}</h4>
                  <p>Quantity: {item.quantity}</p>
                </div>

                <strong>
                  {formatPrice(
                    Number(item.price) * Number(item.quantity)
                  )}
                </strong>
              </div>
            ))}
          </div>

          {/* Payment Information */}
          <div className="details-section">
            <h3>Payment Information</h3>

            <p>
              <strong>Payment Method:</strong>{" "}
              {order.paymentMethod === "cod"
                ? "Cash on Delivery"
                : "UPI (Demo)"}
            </p>

            <h3 className="details-total">
              Total Amount: {formatPrice(order.total)}
            </h3>
          </div>

          {/* Order Tracking */}
          <div className="details-section">
            <h3>Order Tracking</h3>

            <div className="tracking-list">
              {trackingSteps.map((step, index) => (
                <div
                  className={`tracking-step ${
                    index <= activeStep ? "completed" : ""
                  }`}
                  key={step}
                >
                  <div className="tracking-icon">
                    {index <= activeStep ? "✓" : ""}
                  </div>

                  <div className="tracking-text">
                    <h4>{step}</h4>

                    <p>
                      {index < activeStep
                        ? "Completed"
                        : index === activeStep
                        ? "Current Status"
                        : "Pending"}
                    </p>
                  </div>
                </div>
              ))}
            </div>

            <p className="tracking-note">
              Your order tracking status will update when the
              order status changes.
            </p>
          </div>

          {/* Back Button */}
          <button
            className="back-orders-btn"
            onClick={() => navigate("/order-history")}
          >
            Back to My Orders
          </button>

        </div>
      </div>
    </div>
  );
}

export default OrderDetails;
