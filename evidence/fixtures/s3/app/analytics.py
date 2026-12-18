def track(event, user):
    send_to_analytics_provider(event, user_id=user.id, email=user.email)
