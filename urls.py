from main import app
import menu_category as menu
import menuItem as item
import user as user
import admin as admin
#-------------------------MENUCategory-------------
app.add_url_rule("/addMenuCategory",view_func=menu.addMenuCategory,methods=["GET","Post"])
app.add_url_rule("/showAllMenuCategory",view_func=menu.showAllMenuCategory)
app.add_url_rule("/editMenuCategory/<cid>",view_func=menu.editMenuCategory,methods=["GET","POST"])
app.add_url_rule("/deleteMenuCategory/<cid>",view_func=menu.deleteMenuCategory,methods=["GET","POST"])

#-----------------------MenuItem-------------------------------
app.add_url_rule("/addMenuItem",view_func=item.addMenuItem,methods=["GET","Post"])
app.add_url_rule("/showAllMenuItems",view_func=item.showAllMenuItems)
app.add_url_rule("/editMenuItem/<itemid>",view_func=item.editMenuItem,methods=["GET","POST"])
app.add_url_rule("/deleteMenuItem/<itemid>",view_func=item.deleteMenuItem,methods=["GET","POST"])
#----------------Admin---------------------------------#
app.add_url_rule("/adminLogin",view_func=admin.adminLogin,methods=["GET","POST"])
app.add_url_rule("/adminDashboard",view_func=admin.adminDashboard,methods=["GET","POST"])
app.add_url_rule("/adminLogout",view_func=admin.adminLogout)
app.add_url_rule("/showorders",view_func=admin.showorders)
app.add_url_rule("/admin_users",view_func=admin.admin_users)
app.add_url_rule("/orders",view_func=admin.orders)
app.add_url_rule("/report_analytics",view_func=admin.report_analytics)
#---------------User------------------------------------
app.add_url_rule("/",view_func= user.homepage)
app.add_url_rule("/viewcategory/<catid>",view_func= user.viewcategory)
app.add_url_rule("/ViewDetails/<itemid>",view_func= user.ViewDetails,methods=["GET","POST"])
app.add_url_rule("/signup",view_func=user.signup,methods=["GET","POST"])
app.add_url_rule("/login",view_func=user.login,methods=["GET","POST"])
app.add_url_rule("/logout",view_func=user.logout)
app.add_url_rule("/showcart",view_func=user.showcart,methods=["GET","POST"])
app.add_url_rule("/makepayment",view_func=user.makepayment,methods=["GET","POST"])
app.add_url_rule("/about",view_func=user.about,methods=["GET","POST"])