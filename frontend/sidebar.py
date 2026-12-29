import streamlit as st


def render_sidebar():
    with st.sidebar:
        st.title("Splitwise", anchor=False)
        st.caption("Shared expenses, made simple")

        st.subheader("Group members")
        for member in st.session_state.members:
            col1, col2 = st.columns([4, 1])
            col1.write(member)
            if col2.button(
                ":material/delete:",
                key=f"remove_member_{member}",
                help=f"Remove {member}",
                width="content",
            ):
                if len(st.session_state.members) > 1:
                    if any(
                        expense["paid_by"] == member
                        for expense in st.session_state.expenses
                    ):
                        st.toast(
                            f"{member} has paid for an expense and cannot be removed"
                        )
                    else:
                        st.session_state.members.remove(member)
                        st.rerun()

        with st.form("add_member", border=False):
            member_name = st.text_input(
                "Member name",
                placeholder="Add a member",
                label_visibility="collapsed",
            )
            added = st.form_submit_button(
                "Add member",
                icon=":material/person_add:",
                width="stretch",
                key="submit_member",
            )
            if added:
                name = member_name.strip()
                if name and name not in st.session_state.members:
                    st.session_state.members.append(name)
                    st.rerun()
                elif name:
                    st.toast("That member is already in the group")

        st.caption("All expenses are split equally")
