
import React from "react";
import { useNavigate } from "react-router-dom";
import { useCart } from "../../context/cart-context";
import "./cards.css";
import veg1 from "../../assets/images/veg1.png";
import veg2 from "../../assets/images/veg2.png";
import veg3 from "../../assets/images/veg3.png";
import veg4 from "../../assets/images/veg4.png";

import nonv1 from "../../assets/images/nonv1.png";
import nonv2 from "../../assets/images/nonv2.png";
import nonv3 from "../../assets/images/nonv3.png";
import nonv4 from "../../assets/images/nonv4.png";

import fast1 from "../../assets/images/fast1.png";
import fast2 from "../../assets/images/fast2.png";
import fast3 from "../../assets/images/fast3.png";
import fast4 from "../../assets/images/fast4.png";


export const cardData = [
  {
    id: 1,
    title: "Royal Indian Thali ",
    description: " A delicious combo of traditional curries, dal, rice, and roti.A delicious combo of tradi",
    image: veg1,
    price: 450,
    originalPrice: 550,
    brand: "IndiaEatz Collection",
    rating: 4.3,
    reviews: 631,
  },
  {
    id: 2,
    title: "Flavorful Veg Fried Rice ",
    description: "Aromatic rice tossed with fresh vegetables and spices.",
    image: veg2,
    price: 180,
    originalPrice: 220,
    brand: "IndiaEatz Collection",
    rating: 4.4,
    reviews: 420,
  },
  {
    id: 3,
    title: " Creamy Paneer Delight ",
    description: "Soft paneer cubes cooked in a rich, creamy, and flavorful Indian gravy.",
    image: veg3,
    price: 250,
    originalPrice: 300,
    brand: "IndiaEatz Collection",
    rating: 4.5,
    reviews: 520,
  },
  {
    id: 4,
    title: "Classic Chole Bhature",
    description: "Spicy Punjabi-style chickpea curry served with hot, fluffy, golden bhature.",
    image: veg4,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
];

export const nonVegData = [
  {
    id: 5,
    title: "Chicken Curry",
    description: "Tender chicken cooked in a traditional Indian spiced gravy.",
    image: nonv1,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
  {
    id: 6,
    title: " Chicken Biryani",
    description: "Fragrant basmati rice layered with spicy chicken and aromatic herbs.",
    image: nonv2,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
  {
    id: 7,
    title: "Tandoori Chicken Tikka",
    description: "Juicy grilled chicken marinated with Indian spices.",
    image: nonv3,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
  {
    id: 8,
    title: "Authentic Fish Curry",
    description: "Fresh fish cooked in spicy traditional Indian masala.",
    image: nonv4,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  }
];

export const fastFoodData = [
  {
    id: 9,
    title: "Veg Manchurian",
    description: "Crispy vegetable balls tossed in spicy, tangy Indo-Chinese sauce.",
    image: fast1,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
  {
    id: 10,
    title: "Street Style Hakka Noodles",
    description: "Delicious noodles stir-fried with fresh vegetables and savory sauces.",
    image: fast2,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
  {
    id: 11,
    title: "Cheesy Supreme Burger",
    description: "Soft burger layered with cheese, fresh lettuce, and special sauce.",
    image: fast3,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  },
  {
    id: 12,
    title: "Italian Garden Pizza",
    description: "Cheesy pizza topped with fresh vegetables, olives, tomatoes, and herbs.",
    image: fast4,
    price: 350,
    originalPrice: 420,
    brand: "IndiaEatz Collection",
    rating: 4.6,
    reviews: 710,
  }
];





function FoodSection({ title, data }) {
  const navigate = useNavigate();
  const { toggleWishlist, isWishlisted } = useCart();

  return (
    <section className="cards-section">
      <h2 className="cards-heading">{title}</h2>

      <p className="cards-subtitle">
        Discover something delicious for every craving.
      </p>

      <div className="cards-container">
        {data.map((card) => (
          <div className="food-card" key={card.id}>

            <div className="card-image-container">
              <img
                src={card.image}
                alt={card.title}
                className="card-image"
              />

              <button
                type="button"
                className={`wishlist-btn ${isWishlisted(card.id) ? "active" : ""
                  }`}
                onClick={() => toggleWishlist(card)}
              >
                ♥
              </button>
            </div>

            <div className="card-content">
              <h3>{card.title}</h3>

              <p className="card-des">{card.description}</p>

              <div className="card-rating">
                <div>
                  <span className="rating-badge">
                    ★ {card.rating}
                  </span>

                  <span className="review-count">
                    {card.reviews}+ Reviews
                  </span>

                </div>


                <div className="card-price">
                  <span className="current-price">
                    ₹{card.price}
                  </span>

                  <span className="original-price">
                    ₹{card.originalPrice}
                  </span>
                </div>

              </div>

              {/* <div className="card-price">
                  <span className="current-price">
                    ₹{card.price}
                  </span>

                  <span className="original-price">
                    ₹{card.originalPrice}
                  </span>
                </div> */}
            </div>

          </div>
        ))}
      </div>

      <div className="cards-footer">
        <button
          className="view-all-btn"
          onClick={() => navigate("/menu")}
        >
          Explore More →
        </button>
      </div>
    </section>
  );
}


function Cards() {
  return (
    <>
      <FoodSection title="VEG Special" data={cardData} />

      <FoodSection title="NON-VEG Special" data={nonVegData} />

      <FoodSection title="FAST FOOD Special" data={fastFoodData} />
    </>
  );
}

export default Cards;
