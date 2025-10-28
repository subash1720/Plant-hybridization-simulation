import streamlit as st
import random
import pandas as pd

# Setting up the page configuration
st.set_page_config(page_title="🌱 Plant Hybridizer", layout="centered", page_icon="🌿")

st.title("🌱 Intelligent Plant Hybridizer")
st.write("Select two plants to visualize a potential hybrid with its growth timeline, climatic needs, and cultivation guide, or *enter your own custom plants* below.")
st.markdown("---")

# Helper function to generate stable placeholder images
def get_placeholder_url(name, color_code="A0B2C4"):
    """Generates a stable placeholder image URL with the plant name as text."""
    # Using placehold.co for reliable image display across environments
    return f"https://placehold.co/300x200/{color_code}/FFFFFF?text={name.replace(' ', '+')}"

# --- DATA FOR EXISTING HYBRIDS (Now including images and process) ---
# A curated list of real-world plant hybrids and their parentage.
existing_hybrids_data = {
    "Pluot": {
        "Parents": "Plum x Apricot",
        "P_A_Color": "8A2BE2", # Plum
        "P_B_Color": "F4A460", # Apricot
        "H_Color": "B08B5B", # Pluot color
        "Category": "Fruit",
        "Note": "A complex interspecific cross (Prunus species), known for its sweet flavor and smooth skin. Developed by Floyd Zaiger in California.",
        "Process": (
            "1. *Crossing:* Pollen is manually transferred from the apricot flower to the plum flower stigma (or vice-versa).\n"
            "2. *Fruit/Seed Collection:* The resulting fruit is allowed to mature, and the seed (pit) is collected.\n"
            "3. *Embryo Rescue:* The often-immature hybrid embryo is surgically removed and grown on a sterile nutrient medium to ensure viability.\n"
            "4. *Grafting:* The successful seedling is grafted onto a compatible rootstock to grow into a stable, fruiting tree."
        )
    },
    "Triticale": {
        "Parents": "Wheat x Rye",
        "P_A_Color": "F5DEB3", # Wheat
        "P_B_Color": "A0522D", # Rye
        "H_Color": "D2B48C", # Triticale color
        "Category": "Grain",
        "Note": "The first man-made cereal grain, combining the high yield of wheat with the ruggedness and disease resistance of rye. It's a cross between different genera (Triticum x Secale).",
        "Process": (
            "1. *Crossing:* Pollen from rye is used to pollinate wheat flowers.\n"
            "2. *Embryo Culture:* The resulting hybrid embryo is sterile, so it is excised and grown in a laboratory.\n"
            "3. *Chromosome Doubling:* The number of chromosomes in the hybrid is chemically doubled (usually using colchicine) to restore fertility.\n"
            "4. *Stabilization:* The resulting fertile plant is Triticale, which can now produce viable seeds and be propagated normally."
        )
    },
    "Tangelo": {
        "Parents": "Tangerine x Pomelo",
        "P_A_Color": "FFA500", # Tangerine
        "P_B_Color": "FFFACD", # Pomelo
        "H_Color": "FF4500", # Tangelo color
        "Category": "Fruit",
        "Note": "A citrus hybrid known for its easy-to-peel skin, deep orange color, and juicy, slightly tart flesh (e.g., Minneola Tangelo).",
        "Process": (
            "1. *Hand Pollination:* Pollen from one parent (e.g., Pomelo) is transferred to the flower of the other parent (e.g., Tangerine).\n"
            "2. *Seed Collection:* The seeds from the resulting fruit are collected and planted.\n"
            "3. *Selection:* Growers select the seedlings that exhibit the best combination of traits (easy peeling, flavor, yield) from the cross.\n"
            "4. *Cloning:* The selected hybrid is propagated by budding or grafting to maintain the exact genetic combination."
        )
    },
    "Peppermint": {
        "Parents": "Watermint x Spearmint",
        "P_A_Color": "008080", # Watermint
        "P_B_Color": "00FA9A", # Spearmint
        "H_Color": "4B0082", # Peppermint color
        "Category": "Herb",
        "Note": "A naturally occurring, sterile hybrid (Mentha x piperita) favored globally for its high menthol content and strong aroma. It must be propagated vegetatively.",
        "Process": (
            "1. *Natural Crossing:* In areas where Watermint and Spearmint grow together, natural cross-pollination occurs.\n"
            "2. *Hybrid Formation:* The seed from this cross produces the hybrid, but the seed itself is usually sterile (cannot reproduce true to type).\n"
            "3. *Discovery & Selection:* The plant is discovered in the wild or garden, and selected for its high menthol content.\n"
            "4. *Vegetative Propagation:* The hybrid is maintained and distributed by rooting cuttings (cloning) rather than by seed."
        )
    },
    "Broccolini": {
        "Parents": "Broccoli x Chinese Kale",
        "P_A_Color": "008000", # Broccoli
        "P_B_Color": "556B2F", # Chinese Kale
        "H_Color": "228B22", # Broccolini
        "Category": "Vegetable",
        "Note": "A natural hybrid developed in 1993, yielding long, slender stalks with small, sweet florets. It is a cross between two Brassica species.",
        "Process": (
            "1. *Cross-Pollination:* Broccoli and Chinese Kale are cross-pollinated, usually by insects or manually.\n"
            "2. *Seed Selection:* Seeds are harvested from the resulting plant.\n"
            "3. *Stabilization:* Hybrid seeds are grown over several generations, selecting for the desired traits (slender stem, small floret) until the variety stabilizes.\n"
            "4. *Commercialization:* The stable line is introduced commercially."
        )
    },
    "Limequat": {
        "Parents": "Lime x Kumquat",
        "P_A_Color": "F0FFF0", # Lime
        "P_B_Color": "FF4500", # Kumquat
        "H_Color": "F0E68C", # Limequat color
        "Category": "Fruit",
        "Note": "A small, cold-hardy citrus fruit with a sweet rind and tart pulp, created in Florida. It is an intergeneric hybrid (Citrus x Fortunella).",
        "Process": (
            "1. *Crossing:* Pollen is transferred manually from a Kumquat flower to a Lime flower.\n"
            "2. *Seed Germination:* The resulting seeds are germinated.\n"
            "3. *Observation & Selection:* The seedlings are grown, and those displaying the best mix of parent traits (tart pulp, edible rind) are selected.\n"
            "4. *Grafting:* The chosen variety is propagated via grafting for commercial production."
        )
    },
    "Boysenberry": {
        "Parents": "Raspberry x Blackberry",
        "P_A_Color": "B03060", 
        "P_B_Color": "4B0082",
        "H_Color": "8B0000", 
        "Category": "Berry",
        "Note": "A large, dark reddish-purple aggregate fruit, generally considered a complex hybrid involving Raspberry, Blackberry, and Loganberry.",
        "Process": (
            "1. *Complex Crossing:* Initial crossing involves multiple Rubus species (Raspberry, Blackberry, Loganberry).\n"
            "2. *Seed Planting:* Seeds from the resulting fruit are planted to generate thousands of seedlings.\n"
            "3. *Selection:* A specific, highly desirable seedling was selected for its size and flavor on Rudolph Boysen's farm.\n"
            "4. *Vegetative Propagation:* The plant is propagated via cuttings or layering as the hybrid is often sterile or inconsistent from seed."
        )
    },
    "Grapple": {
        "Parents": "Grape x Apple (Infused)",
        "P_A_Color": "4B0082", # Grape
        "P_B_Color": "CD5C5C", # Apple
        "H_Color": "FFA07A", # Infused apple color
        "Category": "Fruit (Note: Non-genetic)",
        "Note": "A commercial product where a Fuji apple is infused with natural and artificial grape flavor, NOT a true genetic hybrid. This process is flavoring, not breeding.",
        "Process": (
            "1. *Harvesting:* Fuji or Gala apples are harvested.\n"
            "2. *Infusion:* Apples are submerged and pressurized with a flavor solution made from concentrated grape flavor and water.\n"
            "3. *Absorption:* The flavor solution is absorbed into the pores of the apple's skin and flesh.\n"
            "4. *Packaging:* The finished, flavored apple is packaged and sold. No breeding or genetic modification is involved."
        )
    }
}

# --- Massively Expanded Plant Image Data (Using Placeholders for Reliability) ---
plant_images = {
    # Vegetables and Herbs 🌶️
    "Tomato": get_placeholder_url("Tomato", "DC143C"),
    "Bell Pepper": get_placeholder_url("Bell Pepper", "FF4500"),
    "Chili Pepper": get_placeholder_url("Chili Pepper", "FF0000"),
    "Cucumber": get_placeholder_url("Cucumber", "3CB371"),
    "Carrot": get_placeholder_url("Carrot", "FF8C00"),
    "Lettuce": get_placeholder_url("Lettuce", "90EE90"),
    "Spinach": get_placeholder_url("Spinach", "228B22"),
    "Kale": get_placeholder_url("Kale", "556B2F"),
    "Broccoli": get_placeholder_url("Broccoli", "008000"),
    "Cauliflower": get_placeholder_url("Cauliflower", "F0F8FF"),
    "Cabbage": get_placeholder_url("Cabbage", "8FBC8F"),
    "Potato": get_placeholder_url("Potato", "D2B48C"),
    "Sweet Potato": get_placeholder_url("Sweet Potato", "E9967A"),
    "Onion": get_placeholder_url("Onion", "DDA0DD"),
    "Garlic": get_placeholder_url("Garlic", "E6E6FA"),
    "Zucchini": get_placeholder_url("Zucchini", "6B8E23"),
    "Butternut Squash": get_placeholder_url("Butternut Squash", "FFD700"),
    "Pumpkin": get_placeholder_url("Pumpkin", "FF4500"),
    "Eggplant": get_placeholder_url("Eggplant", "800080"),
    "Radish": get_placeholder_url("Radish", "A52A2A"),
    "Artichoke": get_placeholder_url("Artichoke", "6A5ACD"),
    "Asparagus": get_placeholder_url("Asparagus", "5F9EA0"),
    "Bean (Common)": get_placeholder_url("Bean (Common)", "3CB371"),
    "Pea (Garden)": get_placeholder_url("Pea (Garden)", "ADFF2F"),
    "Mint (Spearmint)": get_placeholder_url("Mint (Spearmint)", "00FA9A"),

    # Tree and Bush Fruits 🍎
    "Apple": get_placeholder_url("Apple", "CD5C5C"),
    "Orange": get_placeholder_url("Orange", "FFA500"),
    "Grapefruit": get_placeholder_url("Grapefruit", "FFD700"),
    "Lemon": get_placeholder_url("Lemon", "FFFF00"),
    "Avocado": get_placeholder_url("Avocado", "808000"),
    "Mango": get_placeholder_url("Mango", "FF8C00"),
    "Banana": get_placeholder_url("Banana", "F0E68C"),
    "Plum": get_placeholder_url("Plum", "8A2BE2"),
    "Cherry": get_placeholder_url("Cherry", "8B0000"),
    "Peach": get_placeholder_url("Peach", "F4A460"),
    "Mulberry": get_placeholder_url("Mulberry", "800080"),

    # Berry and Vine Fruits 🍇
    "Strawberry": get_placeholder_url("Strawberry", "FF6347"),
    "Blueberry": get_placeholder_url("Blueberry", "4169E1"),
    "Raspberry": get_placeholder_url("Raspberry", "B03060"),
    "Grape": get_placeholder_url("Grape", "4B0082"),
    "Watermelon": get_placeholder_url("Watermelon", "3CB371"),
    "Pineapple": get_placeholder_url("Pineapple", "DAA520"),

    # Grains/Staples 🌾
    "Wheat": get_placeholder_url("Wheat", "F5DEB3"),
    "Maize": get_placeholder_url("Maize", "FFD700"),
    
    # Placeholder for Hybrid Visualization
    "Hybrid": "https://placehold.co/300x200/4682B4/FFFFFF?text=Hybrid+Result"
}

# --- Streamlit Application Logic ---

# Get the list of possible parents (all keys except the 'Hybrid' placeholder)
parent_options = list(plant_images.keys())
parent_options.remove("Hybrid")

# Selection inputs for the main tool
col1, col2 = st.columns(2)
with col1:
    parentA_fixed = st.selectbox("1. Select Parent A", parent_options, key="selectA")
    custom_A = st.text_input("...or enter *Custom Plant A* Name:", key="customA", placeholder="e.g., Elderberry")
with col2:
    parentB_fixed = st.selectbox("2. Select Parent B", parent_options, key="selectB")
    custom_B = st.text_input("...or enter *Custom Plant B* Name:", key="customB", placeholder="e.g., Honeydew Melon")

# --- Logic to Determine Final Parents and Handle Custom Plant Data ---
parentA = parentA_fixed
parentB = parentB_fixed

# If a custom input is provided, override the selectbox value
if custom_A.strip():
    parentA = custom_A.strip()
    if parentA not in plant_images:
        # Add the new custom plant to the image dictionary with a generic placeholder
        plant_images[parentA] = get_placeholder_url(parentA, "708090") 
        
if custom_B.strip():
    parentB = custom_B.strip()
    if parentB not in plant_images:
        # Add the new custom plant to the image dictionary with a generic placeholder
        plant_images[parentB] = get_placeholder_url(parentB, "708090") 
# -------------------------------------------------------------------

def generate_hybrid_data(pA, pB):
    """Generates unique hybrid properties based on the two parents."""
    
    # Default values
    growth_time = f"{random.randint(4, 12)} months" 
    climate = "Moderate temperate, well-balanced drainage and 6 hours of direct sunlight."
    specific_note = "Expected F1 hybrid, requiring consistent monitoring for stable genetics in subsequent generations."
    
    # Check for known successful hybrids (genus-specific)
    if (pA in ["Zucchini", "Pumpkin", "Butternut Squash"] and pB in ["Zucchini", "Pumpkin", "Butternut Squash"]):
        if pA != pB:
            # Different species within the Cucurbita genus often cross-pollinate, but the fruits are usually stable in the F1
            specific_note = f"Successful inter-species cross within the Cucurbita genus. F1 seeds are likely viable, yielding a blend of {pA} and {pB} characteristics, but F2 generation will show wide variation."
            growth_time = f"{random.randint(3, 5)} months"
        
    elif (pA in ["Tomato", "Potato"]) and (pB in ["Tomato", "Potato"]):
        # The famous (and often sterile) Pomato cross (Solanum lycopersicum x Solanum tuberosum)
        specific_note = "Cross between different Solanum species. A graft (Pomato) is possible, but a true sexual hybrid is highly difficult and usually sterile, yielding tubers and small fruit."
        growth_time = f"{random.randint(6, 18)} months"
        
    elif (pA in ["Bean (Common)", "Pea (Garden)"]) and (pB in ["Bean (Common)", "Pea (Garden)"]):
        # Different genera (Phaseolus vs. Pisum)
        specific_note = "Cross between different genera (Phaseolus and Pisum). Extremely unlikely to be successful without advanced genetic techniques. If successful, expect sterile progeny with intermediate vine/bush characteristics."
        
    elif pA.endswith("Mint") and pB.endswith("Mint"):
        # Mentha genus readily hybridizes (like Peppermint is M. aquatica x M. spicata)
        specific_note = f"Highly successful cross within the Mentha genus. The resulting hybrid is likely sterile but can be propagated vegetatively. Expect a unique flavor profile combining {pA} and {pB} notes."
        
    elif "Tree" in pA or "Tree" in pB or "Banana" in pA or "Banana" in pB:
        growth_time = f"{random.randint(18, 60)} months (Time to first fruit)"
        climate = "Requires specialized grafting and temperate conditions with specific chill hour requirements (if pome fruit)."
        specific_note = "A highly complex, often inter-generic cross. Propagation would most likely require grafting onto a compatible rootstock for viability."
        
    
    return {
        "hybrid_name": f"*{pA} x {pB}* Hybrid",
        "growth_time": growth_time,
        "climate": climate,
        "specific_note": specific_note,
        "process": (
            "*--- 🧬 Hybridization Steps (F1 Seed Creation) 🧬 ---*\n\n"
            "\n1️⃣ *Emasculation:* Carefully remove the anthers (pollen sacs) from the female parent's flower before they open.\n"
            "\n2️⃣ *Pollination:* Immediately transfer pollen from the male parent to the stigma of the emasculated flower.\n"
            "\n3️⃣ *Bagging/Tagging:* Cover the pollinated flower to prevent contamination and attach a tag with cross-details.\n"
            "\n4️⃣ *Seed Generation:* Wait for the fruit/pod to ripen, collect the resulting seeds, and store them properly.\n"
            "\n5️⃣ *F1 Trial:* Grow out the F1 seeds. Only plants grown from these seeds are true hybrids. Monitor closely for desired traits.\n"
            "\n*--- 🧑‍🌾 Hybrid Cultivation Guide (Post-F1) 🧑‍🌾 ---*\n\n"
            "\n6️⃣ *Transplanting:* Once F1 seedlings have their first set of true leaves, transplant them carefully into the final growing space, ensuring root disturbance is minimal.\n"
            "\n7️⃣ *Watering:* Maintain consistent soil moisture, especially during the establishment and fruiting phases. Avoid overwatering to prevent root rot.\n"
            "\n8️⃣ *Fertilizing:* Apply a balanced, slow-release fertilizer at planting, followed by a high-potassium feed during the bloom/fruiting stage to maximize yield.\n"
            "\n9️⃣ *Pest Management:* Regularly inspect leaves and stems for pests (like aphids or spider mites). Use organic neem oil or insecticidal soap if necessary.\n"
            "\n🔟 *Harvesting:* Harvest the hybrid fruit/vegetable based on the expected growth time and appearance (e.g., color change, firmness) derived from the parent plants.\n"
        )
    }


if st.button("🌿 Generate Hybrid"):
    if parentA == parentB:
        st.warning("Please select two different parent plants (or enter different custom names).")
    else:
        # Generate data
        data = generate_hybrid_data(parentA, parentB)

        # Display parent and hybrid images side-by-side
        st.subheader("Parents vs. Hybrid")
        c1, c2, c3 = st.columns(3)
        with c1:
            st.image(plant_images[parentA], caption=f"Parent A: {parentA}", use_container_width=True)
        with c2:
            st.image(plant_images["Hybrid"], caption=data["hybrid_name"], use_container_width=True)
        with c3:
            st.image(plant_images[parentB], caption=f"Parent B: {parentB}", use_container_width=True)

        st.markdown("---")
        
        st.subheader("🌾 Hybrid Growth Summary")
        st.markdown(f"*Hybrid Name:* {data['hybrid_name']}")
        st.markdown(f"*Expected Growth Time:* {data['growth_time']}")
        st.markdown(f"*Optimal Climate:* {data['climate']}")
        st.markdown(f"*Feasibility Note:* {data['specific_note']}")
        
        st.subheader("🧑‍🌾 Manual Hybridization & Growing Procedure")
        st.markdown(data['process'])

        st.success("✅ Hybrid profile generated successfully! This is a conceptual visualization for cross-pollination.")

else:
    st.info("👆 Select two plants or enter custom names and click 'Generate Hybrid' to preview results.")

st.markdown("---")

# --- NEW SECTION: Catalogue of Existing Hybrids ---
st.header("🌎 Catalogue of Existing Hybrids")
st.write("Below are examples of real-world hybrid plants developed through intentional cross-breeding:")

# Iterate through the dictionary to display detailed information using expanders
for name, data in existing_hybrids_data.items():
    with st.expander(f"*{name}* ({data['Parents']})"):
        
        st.markdown(f"*Category:* {data['Category']} | *Parentage:* {data['Parents']}")
        st.markdown(f"*Origin Note:* {data['Note']}")
        st.markdown("---")
        
        st.subheader("Visual Summary")
        
        # Display images for existing hybrids
        parent_a_name = data["Parents"].split(' x ')[0]
        # Handle cases like "Tangerine x Pomelo/Grapefruit" where the second parent has a '/'
        parent_b_name = data["Parents"].split(' x ')[1].split('/')[0] 
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.image(get_placeholder_url(parent_a_name, data["P_A_Color"]), caption=f"Parent A: {parent_a_name}", use_container_width=True)
        with c2:
            st.image(get_placeholder_url(name, data["H_Color"]), caption=f"Hybrid: {name}", use_container_width=True)
        with c3:
            st.image(get_placeholder_url(parent_b_name, data["P_B_Color"]), caption=f"Parent B: {parent_b_name}", use_container_width=True)
            
        st.subheader("Creation Process")
        st.markdown(data['Process'])

st.caption("Note: 'Hybridization' in agriculture can include genetic crosses (like Pluot) or flavoring (like Grapple).")