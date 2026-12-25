import React, { useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useCart } from "../../context/cart-context";

import {
  cardData,
  nonVegData,
  fastFoodData,
} from "../../components/card/cards";

import "./product.css";

function Product() {
  const navigate = useNavigate();

  const { addToCart, toggleWishlist, isWishlisted } = useCart();

  const [searchTerm, setSearchTerm] = useState("");
  const [selectedCategory, setSelectedCategory] = useState("All");

  const allProducts = useMemo(
    () => [
      ...cardData.map((product) => ({
        ...product,
        category: "Veg",
      })),

      ...nonVegData.map((product) => ({
        ...product,
        category: "Non-Veg",
      })),

      ...fastFoodData.map((product) => ({
        ...product,
        category: "Fast Food",
      })),
    ],
    []
  );

  const filteredProducts = allProducts.filter((product) => {
    const title = (product.title || "").toLowerCase();
    const description = (product.description || "").toLowerCase();

    const matchesCategory =
      selectedCategory === "All" ||
      product.category === selectedCategory;

    const matchesSearch =
      title.includes(searchTerm.toLowerCase()) ||
      description.includes(searchTerm.toLowerCase());

    return matchesCategory && matchesSearch;
  });

  // VIEW PRODUCT DETAILS
  const handleViewDetails = (product) => {
    navigate("/cart-detail", {
      state: {
        product: product,
      },
    });
  };

  // ADD TO CART
  const handleAddToCart = (product) => {
    addToCart({
      ...product,
      quantity: 1,
    });

    alert(`${product.title.trim()} added to cart!`);
  };

  // ORDER NOW
  const handleOrderNow = (product) => {
    addToCart({
      ...product,
      quantity: 1,
    });

    navigate("/checkout");
  };

  return (
    <div className="catalog-page">
      <div className="catalog-container">

        <div className="catalog-heading">
          <h2>Our Delicious Products</h2>
          <p>Discover something delicious for every craving.</p>
        </div>

        {/* SEARCH */}
        <div className="catalog-search">
          <input
            type="text"
            placeholder="Search delicious food..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
          />
        </div>

        {/* CATEGORY FILTER */}
        <div className="catalog-filters">
          {["All", "Veg", "Non-Veg", "Fast Food"].map(
            (category) => (
              <button
                key={category}
                type="button"
                className={
                  selectedCategory === category
                    ? "selected"
                    : ""
                }
                onClick={() => setSelectedCategory(category)}
              >
                {category}
              </button>
            )
          )}
        </div>

        <p className="catalog-count">
          Showing {filteredProducts.length} products
        </p>

        {/* PRODUCT GRID */}
        <div className="catalog-grid">
          {filteredProducts.length > 0 ? (
            filteredProducts.map((product) => {
              const wishlisted = isWishlisted(product.id);

              return (
                <div
                  className="catalog-card"
                  key={product.id}
                >

                  <div className="catalog-image">
                    <img
                      src={product.image}
                      alt={product.title}
                    />

                    <button
                      type="button"
                      className={`catalog-heart ${
                        wishlisted ? "selected-heart" : ""
                      }`}
                      onClick={() => toggleWishlist(product)}
                      aria-label="Toggle wishlist"
                    >
                      ♥
                    </button>
                  </div>

                  <div className="catalog-info">

                    <h3>{product.title.trim()}</h3>

                    <p className="catalog-description">
                      {product.description}
                    </p>

                    <div className="catalog-details-row">

                      <span className="catalog-rating">
                        ★ {product.rating}
                      </span>

                      <span className="catalog-reviews">
                        {product.reviews}+ Reviews
                      </span>

                      <div className="catalog-price">
                        <span className="catalog-current-price">
                          ₹{product.price}
                        </span>

                        <span className="catalog-old-price">
                          ₹{product.originalPrice}
                        </span>
                      </div>

                    </div>

                    {/* ACTION BUTTONS */}
                    <div className="catalog-actions">

                      <button
                        type="button"
                        className="catalog-view-btn"
                        onClick={() =>
                          handleViewDetails(product)
                        }
                      >
                        View Details
                      </button>

                      <button
                        type="button"
                        className="catalog-cart-btn"
                        onClick={() =>
                          handleAddToCart(product)
                        }
                      >
                        Add to Cart
                      </button>

                      <button
                        type="button"
                        className="catalog-order-btn"
                        onClick={() =>
                          handleOrderNow(product)
                        }
                      >
                        Order Now
                      </button>

                    </div>

                  </div>
                </div>
              );
            })
          ) : (
            <div className="catalog-empty">
              <h3>No Products Found!</h3>
              <p>Try another food name or category.</p>
            </div>
          )}
        </div>

      </div>
    </div>
  );
}

export default Product;