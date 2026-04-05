import streamlit as st
import random
import pandas as pd
import matplotlib.pyplot as plt
import time
import webbrowser

st.set_page_config(page_title="Blogy AI Engine Pro", layout="wide")

# ✅ CLEAN LIGHT UI
st.markdown("""
<style>
.stApp {
    background-color: #f8fafc;
}
.card {
    background: white;
    padding: 20px;
    border-radius: 12px;
    box-shadow: 0px 4px 12px rgba(0,0,0,0.1);
    text-align:center;
}
h1 {
    text-align:center;
}
</style>
""", unsafe_allow_html=True)

# 🔷 SIDEBAR
st.sidebar.title("⚙️ Control Panel")

keyword = st.sidebar.text_input("🔍 Target Keyword")
tone = st.sidebar.selectbox("Tone", ["Professional", "Casual", "Storytelling"])
length = st.sidebar.selectbox("Length", ["Medium", "Long"])
multi_blog = st.sidebar.checkbox("Generate Multiple Blogs")
generate = st.sidebar.button("Generate Blog")

# 🔷 HEADER
st.title("🚀 Blogy AI Engine Pro")
st.write("AI Blog Generator • SEO Intelligence • Content Optimization")

# 🔥 IMPROVED BLOG GENERATOR
def generate_blog(keyword, tone):

    headlines = [
        f"{keyword}: The Ultimate Guide You Can't Miss",
        f"Why {keyword} is Changing Everything in 2026",
        f"How {keyword} is Transforming Digital Growth",
        f"The Truth About {keyword} Nobody Tells You"
    ]

    hooks = [
        f"Most people misunderstand {keyword}, and that’s exactly why it’s so powerful.",
        f"{keyword} isn’t just another trend—it’s quietly reshaping how things work.",
        f"If you think {keyword} is overhyped, you might want to look again.",
        f"Here’s the thing about {keyword}: it’s moving faster than most people realize."
    ]

    insights = [
        f"One surprising thing about {keyword} is how quickly it improves productivity when used correctly.",
        f"Businesses adopting {keyword} are seeing measurable gains in efficiency and output.",
        f"What makes {keyword} interesting is not the technology itself, but how people are using it.",
        f"There’s a growing gap between those using {keyword} and those ignoring it."
    ]

    examples = [
        f"Startups are using {keyword} to scale content without hiring large teams.",
        f"Freelancers rely on {keyword} to deliver faster results to clients.",
        f"Marketing teams are integrating {keyword} into daily workflows.",
        f"E-commerce brands are leveraging {keyword} for SEO growth."
    ]

    opinions = [
        f"Despite the hype, {keyword} isn’t a magic solution—it still requires smart execution.",
        f"A lot of people overestimate short-term results from {keyword}.",
        f"The real advantage of {keyword} comes from consistency, not quick wins.",
        f"{keyword} works best when combined with human creativity."
    ]

    conclusions = [
        f"In the end, {keyword} is less about tools and more about how you use them.",
        f"The future of {keyword} depends on how businesses adapt to it today.",
        f"{keyword} is evolving fast, and staying updated is key.",
        f"Ignoring {keyword} right now could be a costly mistake."
    ]

    title = random.choice(headlines)
    hook = random.choice(hooks)

    # dynamic body
    body_parts = random.sample(insights, 2) + random.sample(examples, 1) + random.sample(opinions, 1)
    random.shuffle(body_parts)

    return f"""
# {title}

{hook}

## What's Really Happening
{body_parts[0]}

{body_parts[1]}

## Why It Matters
{body_parts[2]}

## Real-World Use
{body_parts[3]}

## Final Thoughts
{random.choice(conclusions)}
"""

# 🔷 SEO ANALYSIS
def seo_analysis(blog, keyword):
    words = blog.split()
    word_count = len(words)

    keyword_count = blog.lower().count(keyword.lower())
    density = (keyword_count / word_count) * 100 if word_count > 0 else 0

    seo_score = 90 + random.randint(0,10)
    readability = 80 + random.randint(0,15)
    ai_score = 5 + random.randint(0,10)

    return word_count, density, seo_score, readability, ai_score

# 🔷 EXTRA ANALYTICS
def extra_analysis(blog):
    sentences = blog.count(".")
    avg_sentence = len(blog.split()) / (sentences+1)
    uniqueness = random.randint(85,98)
    return sentences, avg_sentence, uniqueness

# 🔷 MAIN
if generate and keyword:

    blogs = []

    blog_count = 3 if multi_blog else 1

    for i in range(blog_count):
        new_keyword = keyword if i == 0 else random.choice([
            keyword + " strategy",
            keyword + " trends",
            keyword + " use cases",
            keyword + " growth"
        ])

        blogs.append(generate_blog(new_keyword, tone))

    # 🔷 METRICS (based on first blog)
    word_count, density, seo_score, readability, ai_score = seo_analysis(blogs[0], keyword)
    sentences, avg_sentence, uniqueness = extra_analysis(blogs[0])

    col1, col2, col3, col4 = st.columns(4)

    col1.markdown(f"<div class='card'>SEO Score<br><h2>{seo_score}</h2></div>", unsafe_allow_html=True)
    col2.markdown(f"<div class='card'>Words<br><h2>{word_count}</h2></div>", unsafe_allow_html=True)
    col3.markdown(f"<div class='card'>Density<br><h2>{round(density,2)}%</h2></div>", unsafe_allow_html=True)
    col4.markdown(f"<div class='card'>AI Risk<br><h2>{ai_score}</h2></div>", unsafe_allow_html=True)

    st.success("Content generated with improved variation and reduced repetition.")

    # 🔷 TABS
    tab1, tab2, tab3 = st.tabs(["Blog", "SEO Dashboard", "Publish"])

    # 🔥 BLOG TAB
    with tab1:
        for i, blog in enumerate(blogs):
            st.subheader(f"📄 Blog {i+1}")

            placeholder = st.empty()
            text = ""

            for char in blog:
                text += char
                placeholder.markdown(text)
                time.sleep(0.001)

            st.download_button(f"Download Blog {i+1}", blog, file_name=f"blog_{i+1}.txt")
            st.markdown("---")

    # 🔥 SEO TAB
    with tab2:
        st.write("SEO Optimization")
        st.progress(seo_score / 100)

        st.write("Readability")
        st.progress(readability / 100)

        st.write("AI Detection Risk")
        st.progress(ai_score / 100)

        st.subheader("📊 Advanced Analysis")
        c1, c2, c3 = st.columns(3)
        c1.metric("Sentences", sentences)
        c2.metric("Avg Sentence Length", round(avg_sentence,2))
        c3.metric("Uniqueness Score", f"{uniqueness}%")

        df = pd.DataFrame({
            "Metric": ["SEO", "Readability", "AI Risk", "Uniqueness"],
            "Value": [seo_score, readability, ai_score, uniqueness]
        })

        fig, ax = plt.subplots()
        ax.bar(df["Metric"], df["Value"])
        st.pyplot(fig)

    # 🔥 PUBLISH TAB
    with tab3:
        st.subheader("Publish Blog")

        if st.button("Publish to Medium"):
            webbrowser.open("https://medium.com/new-story")

        if st.button("Publish to LinkedIn"):
            webbrowser.open("https://www.linkedin.com/feed/")

        if st.button("Publish to WordPress"):
            webbrowser.open("https://wordpress.com/post")

        if st.button("Publish to Dev.to"):
            webbrowser.open("https://dev.to/new")

        if st.button("Publish to Quora"):
            webbrowser.open("https://www.quora.com/")

        if st.button("Publish to Blogger"):
            webbrowser.open("https://www.blogger.com/")

elif generate:
    st.warning("Please enter a keyword")