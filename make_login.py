from pathlib import Path

login = """<!DOCTYPE html>
<html>
<head>
<meta charset="UTF-8">
<title>Login - StockFlow</title>
<link rel="stylesheet" href="{{ url_for('static', filename='css/style.css') }}">
</head>
<body class="login-body">
<div class="login-card">
<div class="login-logo">Stock<span>Flow</span></div>
<p class="login-sub">Pritam's Product Management</p>

{% with messages = get_flashed_messages(with_categories=true) %}
{% if messages %}
{% for c,m in messages %}
<div class="flash {{c}}">{{m}}</div>
{% endfor %}
{% endif %}
{% endwith %}

{% if show_register %}
<h2>Create Account</h2>
<form method="POST" action="{{ url_for('register') }}" class="product-form" style="grid-template-columns:1fr">
<label>Full Name<input name="name" required></label>
<label>Username<input name="username" required></label>
<label>Password<input type="password" name="password" required></label>
<button class="primary full" type="submit">Create Account</button>
</form>
<p class="login-switch">Already have account? <a href="/login">Login</a></p>
{% else %}
<h2>Welcome Back</h2>
<form method="POST" action="{{ url_for('login') }}" class="product-form" style="grid-template-columns:1fr">
<label>Username<input name="username" required></label>
<label>Password<input type="password" name="password" required></label>
<button class="primary full" type="submit">Login</button>
</form>
<div class="login-demo">Demo Login<br><b>Username:</b> pritam &nbsp; <b>Password:</b> pritam123</div>
<p class="login-switch">No account? <a href="/register">Register</a></p>
{% endif %}
</div>
</body>
</html>"""

Path("templates").mkdir(exist_ok=True)
Path("templates/login.html").write_text(login, encoding="utf-8")
print("HOYE GECHE!")