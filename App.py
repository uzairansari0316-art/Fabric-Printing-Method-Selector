import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Fabric Printing Method Selector",
    page_icon="🎨",
    layout="wide"
)

METHODS = {
    "Screen Printing": {
        "fabrics": ["Cotton", "Polyester", "Cotton Blends", "Viscose"],
        "best": "Medium and large production",
        "advantages": ["Good colour coverage", "Durable prints", "Economical for bulk"],
        "disadvantages": ["Screen preparation required", "Not ideal for small orders"],
        "speed": "Fast after setup",
        "cost": "Medium setup cost"
    },

    "Rotary Screen Printing": {
        "fabrics": ["Cotton", "Polyester", "Viscose", "Cotton Blends"],
        "best": "Very large production",
        "advantages": ["High production speed", "Continuous printing", "Consistent designs"],
        "disadvantages": ["High machine cost", "Expensive setup"],
        "speed": "Very fast",
        "cost": "High setup cost"
    },

    "Flatbed Screen Printing": {
        "fabrics": ["Cotton", "Polyester", "Viscose"],
        "best": "Medium production",
        "advantages": ["Good colour control", "Detailed designs"],
        "disadvantages": ["Slower than rotary printing", "Screen preparation required"],
        "speed": "Medium",
        "cost": "Medium"
    },

    "Digital Printing": {
        "fabrics": ["Cotton", "Polyester", "Silk", "Nylon", "Viscose"],
        "best": "Small orders and complex designs",
        "advantages": ["High design quality", "Many colours", "No screen required"],
        "disadvantages": ["Machine cost can be high", "Pretreatment may be required"],
        "speed": "Fast for small orders",
        "cost": "Medium to high"
    },

    "Block Printing": {
        "fabrics": ["Cotton", "Silk", "Linen", "Viscose"],
        "best": "Traditional and handmade designs",
        "advantages": ["Traditional appearance", "Simple equipment", "Good for crafts"],
        "disadvantages": ["Labour intensive", "Slow production"],
        "speed": "Slow",
        "cost": "Low equipment cost"
    },

    "Roller Printing": {
        "fabrics": ["Cotton", "Silk", "Linen", "Viscose"],
        "best": "Large continuous production",
        "advantages": ["High production speed", "Fine patterns", "Consistent results"],
        "disadvantages": ["High setup cost", "Limited design flexibility"],
        "speed": "Fast",
        "cost": "High setup cost"
    },

    "Sublimation Printing": {
        "fabrics": ["Polyester"],
        "best": "Polyester sportswear and garments",
        "advantages": ["Bright colours", "Good details", "No heavy surface ink layer"],
        "disadvantages": ["Mainly suitable for polyester", "Heat transfer required"],
        "speed": "Fast",
        "cost": "Medium"
    },

    "Discharge Printing": {
        "fabrics": ["Cotton"],
        "best": "Special effects on suitable dyed cotton",
        "advantages": ["Soft feel", "Special colour effects"],
        "disadvantages": ["Requires compatible dyes", "Chemical control required"],
        "speed": "Medium",
        "cost": "Medium"
    },

    "Resist Printing": {
        "fabrics": ["Cotton", "Silk", "Wool", "Viscose"],
        "best": "Traditional decorative patterns",
        "advantages": ["Unique designs", "Traditional effects"],
        "disadvantages": ["More processing steps", "Time consuming"],
        "speed": "Slow",
        "cost": "Variable"
    }
}


st.title("🎨 Fabric Printing Method Selector")

st.write(
    "Select your fabric and production requirements "
    "to find a suitable printing method."
)

st.sidebar.header("Project Selection")

fabric = st.sidebar.selectbox(
    "Select Fabric Type",
    ["Cotton", "Polyester", "Silk", "Wool",
     "Linen", "Nylon", "Viscose", "Cotton Blends"]
)

quantity = st.sidebar.selectbox(
    "Production Quantity",
    ["Small", "Medium", "Large", "Very Large"]
)

design = st.sidebar.selectbox(
    "Design Type",
    ["Simple", "Medium", "Complex / Photographic"]
)

priority = st.sidebar.selectbox(
    "Main Priority",
    ["Low Setup Cost", "High Speed", "Fine Detail"]
)


def get_recommendations():

    scores = {}

    for name, data in METHODS.items():

        score = 0

        if fabric in data["fabrics"]:
            score += 4
        else:
            score -= 3

        if quantity == "Small":
            if name == "Digital Printing":
                score += 5
            if name == "Block Printing":
                score += 2

        elif quantity == "Medium":
            if name in ["Screen Printing",
                        "Flatbed Screen Printing"]:
                score += 3

        else:
            if name in ["Rotary Screen Printing",
                        "Roller Printing",
                        "Screen Printing"]:
                score += 5

        if design == "Complex / Photographic":
            if name == "Digital Printing":
                score += 6

        elif design == "Simple":
            if name in ["Screen Printing",
                        "Block Printing"]:
                score += 3

        if priority == "Low Setup Cost":
            if name == "Block Printing":
                score += 3

        elif priority == "High Speed":
            if name in ["Rotary Screen Printing",
                        "Roller Printing"]:
                score += 4

        elif priority == "Fine Detail":
            if name == "Digital Printing":
                score += 5

        scores[name] = score

    return sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )


st.divider()

if st.button("Find Best Printing Method", type="primary"):

    recommendations = get_recommendations()

    st.subheader("Recommended Printing Methods")

    for name, score in recommendations[:3]:

        st.success(f"{name} | Suitability Score: {score}")

        st.write(
            f"Best For: {METHODS[name]['best']}"
        )

        st.write("---")


st.header("Explore Printing Methods")

selected = st.selectbox(
    "Choose Printing Method",
    list(METHODS.keys())
)

info = METHODS[selected]

st.subheader(selected)

st.write("**Suitable Fabrics:**", ", ".join(info["fabrics"]))

st.write("**Best For:**", info["best"])

col1, col2 = st.columns(2)

with col1:
    st.write("### Advantages")

    for item in info["advantages"]:
        st.write("✅", item)

with col2:
    st.write("### Disadvantages")

    for item in info["disadvantages"]:
        st.write("❌", item)

st.write("**Production Speed:**", info["speed"])

st.write("**Typical Cost:**", info["cost"])

st.divider()

st.header("Compare Printing Methods")

compare = st.multiselect(
    "Select methods to compare",
    list(METHODS.keys()),
    default=["Screen Printing", "Digital Printing"]
)

if compare:

    data = []

    for method in compare:

        info = METHODS[method]

        data.append({
            "Method": method,
            "Best For": info["best"],
            "Fabric": ", ".join(info["fabrics"]),
            "Speed": info["speed"],
            "Cost": info["cost"]
        })

    df = pd.DataFrame(data)

    st.dataframe(
        df,
        use_container_width=True,
        hide_index=True
    )

st.info(
    "Note: Recommendations are educational guidance. "
    "Always conduct fabric and printing trials before bulk production."
)
