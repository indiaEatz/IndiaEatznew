
import React, { useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import { useCart } from "../../context/cart-context";
import { cardData, nonVegData, fastFoodData } from "../../components/card/cards";
import "./product.css";

function Product() {
  const navigate = useNavigate();
  const { addToCart, toggleWishlist, isWishlisted } = useCart();

  const [searchTerm, setSearchTerm] = useState("");
  const [selectedCategory, setSelectedCategory] = useState("All");
  const [selectedPrice, setSelectedPrice] = useState("All");
  const [sortOrder, setSortOrder] = useState("");
  const [showFilter, setShowFilter] = useState(false);
  const [activeSection, setActiveSection] = useState("Sort");

  const allProducts = useMemo(() => [
    ...cardData.map(p => ({ ...p, category: "Veg" })),
    ...nonVegData.map(p => ({ ...p, category: "Non-Veg" })),
    ...fastFoodData.map(p => ({ ...p, category: "Fast Food" }))
  ], []);

  // FILTER AND SORT PRODUCTS
  const filteredProducts = allProducts
    .filter(p => {
      const search = searchTerm.toLowerCase();

      const matchesSearch =
        (p.title || "").toLowerCase().includes(search) ||
        (p.description || "").toLowerCase().includes(search);

      const matchesCategory =
        selectedCategory === "All" || p.category === selectedCategory;

      const matchesPrice =
        selectedPrice === "All" ||
        (selectedPrice === "Under200" && p.price < 200) ||
        (selectedPrice === "200-500" && p.price >= 200 && p.price <= 500) ||
        (selectedPrice === "Above500" && p.price > 500);

      return matchesSearch && matchesCategory && matchesPrice;
    })
    .sort((a, b) =>
      sortOrder === "low" ? a.price - b.price :
      sortOrder === "high" ? b.price - a.price : 0
    );

  const clearFilters = () => {
    setSelectedCategory("All");
    setSelectedPrice("All");
    setSortOrder("");
  };

  const handleAddToCart = (product) => {
    addToCart({ ...product, quantity: 1 });
    alert(`${product.title.trim()} added to cart!`);
  };

  const handleOrderNow = (product) => {
    addToCart({ ...product, quantity: 1 });
    navigate("/checkout");
  };

  // FILTER OPTIONS
  const filterOptions = {
    Sort: [
      ["", "Relevance (Default)"],
      ["low", "Price: Low to High"],
      ["high", "Price: High to Low"]
    ],
    Category: [
      ["All", "All Categories"],
      ["Veg", "Veg"],
      ["Non-Veg", "Non-Veg"],
      ["Fast Food", "Fast Food"]
    ],
    Price: [
      ["All", "All Prices"],
      ["Under200", "Under ₹200"],
      ["200-500", "₹200 - ₹500"],
      ["Above500", "Above ₹500"]
    ]
  };

  const currentValue = activeSection === "Sort"
    ? sortOrder
    : activeSection === "Category"
    ? selectedCategory
    : selectedPrice;

  const handleOptionChange = (value) => {
    if (activeSection === "Sort") setSortOrder(value);
    if (activeSection === "Category") setSelectedCategory(value);
    if (activeSection === "Price") setSelectedPrice(value);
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
            onChange={e => setSearchTerm(e.target.value)}
          />
        </div>

        {/* FILTER BUTTONS */}
        <div className="catalog-filter-bar">
          <button onClick={() => {
            setActiveSection("Sort");
            setShowFilter(true);
          }}>
            Filter <span>☷</span>
          </button>

          <button  className="sort-icon" onClick={() => {
            setActiveSection("Sort");
            setShowFilter(true);
          }}>
            Sort By <span>⌄</span>
          </button>
        </div>

        <p className="catalog-count">
          Showing {filteredProducts.length} products
        </p>

        {/* FILTER POPUP */}
        {showFilter && (
          <div className="filter-overlay" onClick={() => setShowFilter(false)}>
            <div className="filter-modal" onClick={e => e.stopPropagation()}>

              <div className="filter-header">
                <h2>Filter</h2>
                <button onClick={() => setShowFilter(false)}>✕</button>
              </div>

              <div className="filter-body">

                {/* LEFT SIDEBAR */}
                <div className="filter-sidebar">
                  {["Sort", "Category", "Price"].map(section => (
                    <button
                      key={section}
                      className={activeSection === section ? "active" : ""}
                      onClick={() => setActiveSection(section)}
                    >
                      {section === "Price" ? "Price Range" :
                       section === "Category" ? "Food-Category" : section}
                    </button>
                  ))}
                </div>

                {/* RIGHT CONTENT */}
                <div className="filter-content">
                  <h4>
                    {activeSection === "Sort" ? "SORT BY" :
                     activeSection === "Category" ? "SELECT CATEGORY" :
                     "SELECT PRICE RANGE"}
                  </h4>

                  {filterOptions[activeSection].map(([value, label]) => (
                    <label className="filter-option" key={value}>
                      <input
                        type="radio"
                        name={activeSection}
                        value={value}
                        checked={currentValue === value}
                        onChange={() => handleOptionChange(value)}
                      />
                      <span>{label}</span>
                    </label>
                  ))}
                </div>

              </div>

              {/* FOOTER */}
              <div className="filter-footer">
                <button className="clear-filter" onClick={clearFilters}>
                  Clear
                </button>

                <button className="apply-filter" onClick={() => setShowFilter(false)}>
                  Apply
                </button>
              </div>

            </div>
          </div>
        )}

        {/* PRODUCT GRID */}
        <div className="catalog-grid">
          {filteredProducts.length > 0 ? (
            filteredProducts.map(product => (
              <div className="catalog-card" key={product.id}>

                <div className="catalog-image">
                  <img src={product.image} alt={product.title} />

                  <button
                    className={`catalog-heart ${
                      isWishlisted(product.id) ? "selected-heart" : ""
                    }`}
                    onClick={() => toggleWishlist(product)}
                    aria-label="Toggle wishlist"
                  >
                    ♥
                  </button>
                </div>

                <div className="catalog-info">
                  <h3>{product.title.trim()}</h3>
                  <p className="catalog-description">{product.description}</p>

                  <div className="catalog-details-row">
                    <span className="catalog-rating">★ {product.rating}</span>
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

                  <div className="catalog-actions">
                    <button
                      className="catalog-view-btn"
                      onClick={() => navigate("/cart-detail", {
                        state: { product }
                      })}
                    >
                      View Details
                    </button>

                    <button
                      className="catalog-cart-btn"
                      onClick={() => handleAddToCart(product)}
                    >
                      Add to Cart
                    </button>

                    <button
                      className="catalog-order-btn"
                      onClick={() => handleOrderNow(product)}
                    >
                      Order Now
                    </button>
                  </div>
                </div>
              </div>
            ))
          ) : (
            <div className="catalog-empty">
              <h3>No Products Found!</h3>
              <p>No products match your search or selected filters.</p>
              <button onClick={() => {
                setSearchTerm("");
                clearFilters();
              }}>
                Clear Filters
              </button>
            </div>
          )}
        </div>

      </div>
    </div>
  );
}

export default Product;
