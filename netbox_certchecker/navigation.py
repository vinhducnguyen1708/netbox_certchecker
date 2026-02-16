from netbox.plugins import PluginMenuButton, PluginMenuItem

# Nút "Add" màu xanh lá (dùng class CSS trực tiếp thay vì ButtonColorChoices)
certchecker_buttons = [
    PluginMenuButton(
        link='plugins:netbox_certchecker:certificate_add',
        title='Add',
        icon_class='mdi mdi-plus-thick',
        color='green',   # NetBox 4.x: chấp nhận class CSS cơ bản
    )
]

menu_items = (
    PluginMenuItem(
        link='plugins:netbox_certchecker:certificate_list',
        link_text='Certchecker',
        buttons=certchecker_buttons
    ),
)
