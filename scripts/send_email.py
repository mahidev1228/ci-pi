import os
import smtplib
from email.message import EmailMessage


def send_notification():
    sender = os.environ["GMAIL_USERNAME"]
    password = os.environ["GMAIL_APP_PASSWORD"]
    receiver = os.environ["EMAIL_TO"]

    status = os.environ["CI_STATUS"]

    workflow = os.getenv("GITHUB_WORKFLOW_NAME", "Python CI")
    repository = os.getenv("GITHUB_REPOSITORY_NAME", "Unknown")
    branch = os.getenv("GITHUB_BRANCH", "Unknown")
    run_url = os.getenv("GITHUB_RUN_URL", "Not available")

    success = status == "success"

    subject = f"SUCCESS: {workflow}" if success else f"FAILURE: {workflow}"

    body = f"""
            Hello! Brooooooo!!!! We made it through the CI pipeline! 🎉

            Your GitHub CI pipeline has completed.

            Repository: {repository}
            Branch: {branch}
            Workflow: {workflow}
            Status: {status.upper()}

            Workflow details:
            {run_url}

            Regards,
            Your CI Automation
            """

    message = EmailMessage()
    message["Subject"] = subject
    message["From"] = sender
    message["To"] = receiver
    message.set_content(body)

    with smtplib.SMTP("smtp.gmail.com", 587) as smtp:
        smtp.starttls()
        smtp.login(sender, password.replace(" ", ""))
        smtp.send_message(message)

    print(f"Email notification sent: {status.upper()}")


if __name__ == "__main__":
    send_notification()
