import streamlit as st
import requests

st.set_page_config(page_title="GitHub Repo Analyzer", page_icon="🚀")

st.title("🚀 GitHub Repo Analyzer")

user_name = st.text_input("Enter the GitHub Username:")

if user_name:

    url = f"https://api.github.com/users/{user_name}/repos"
    response = requests.get(url)
    data = response.json()

    if isinstance(data, list):

        # sort by stars
        sorted_repos = sorted(
            data,
            key=lambda x: x["stargazers_count"],
            reverse=True
        )

        st.subheader(f"Repositories of {user_name}")
        st.write("")

        total_repos = len(sorted_repos)

        for repo in sorted_repos:
            st.write(
                f"📦 **{repo['name']}**  | ⭐ {repo['stargazers_count']}"
            )
            st.write(f"🔗 {repo['html_url']}")
            st.write("---")

        st.success(f"Total Repositories: {total_repos}")

        # save file
        with open("repos.txt", "w", encoding="utf-8") as f:
            for repo in sorted_repos:
                f.write(f"{repo['name']} ⭐ {repo['stargazers_count']}\n")

        st.info("Saved repo list to repos.txt")

    else:
        st.error("Something went wrong (invalid user or API limit)")