import folium

def sort_by_time(arr):
    return sorted(arr, key=lambda img: img.get("datetime") or "")


def create_map(images_data):
    gps_images = [img for img in images_data if img.get("latitude") is not None and img.get("longitude") is not None]
    if not gps_images:
        return "<h2>No GPS data found</h2>"


    gps_images = sort_by_time(gps_images)

    center_lat = sum(img["latitude"] for img in gps_images) / len(gps_images)
    center_lon = sum(img["longitude"] for img in gps_images) / len(gps_images)

    m = folium.Map(location=[center_lat, center_lon], zoom_start=8)


    device_colors = {}
    available_colors = ['blue', 'green', 'red', 'purple', 'orange', 'darkred', 'cadetblue', 'darkblue', 'darkgreen']
    path_coordinates = []

    for img in gps_images:
        lat = img["latitude"]
        lon = img["longitude"]
        path_coordinates.append([lat, lon])

        make = img.get("camera_make", "Unknown")
        if make not in device_colors:
            color_index = len(device_colors) % len(available_colors)
            device_colors[make] = available_colors[color_index]

        color = device_colors[make]
        filename = img.get('filename', 'N/A')
        date_time = img.get('datetime', 'N/A')
        camera = img.get('camera_model', 'לא ידוע')



        html_content = f"""
        <div style="font-family: system-ui, -apple-system, sans-serif; text-align: right; direction: rtl; padding: 5px;">
            <h4 style="margin: 0 0 10px 0; color: #111827; border-bottom: 2px solid #e5e7eb; padding-bottom: 5px; font-size: 14px;">
                {filename}
            </h4>
            <table style="width: 100%; font-size: 12px; border-collapse: collapse;">
                <tr>
                    <td style="padding: 4px 0; color: #6b7280; font-weight: bold; width: 40px;">תאריך:</td>
                    <td style="padding: 4px 0; text-align: left; direction: ltr; color: #111827;">{date_time}</td>
                </tr>
                <tr>
                    <td style="padding: 4px 0; color: #6b7280; font-weight: bold;">מכשיר:</td>
                    <td style="padding: 4px 0; text-align: left; direction: ltr; color: #111827;">{camera}</td>
                </tr>
                <tr>
                    <td style="padding: 4px 0; color: #6b7280; font-weight: bold;">מיקום:</td>
                    <td style="padding: 4px 0; text-align: left; direction: ltr; font-size: 11px; color: #2563eb;">
                        {lat:.5f}, {lon:.5f}
                    </td>
                </tr>
            </table>
        </div>
        """

        popup_iframe = folium.IFrame(html=html_content, width=220, height=130)
        custom_popup = folium.Popup(popup_iframe, max_width=250)

        folium.Marker(
            location=[lat, lon],
            popup=custom_popup,
            tooltip=f"{filename} - {camera}",
            icon=folium.Icon(color=color, icon="camera", prefix="fa")
        ).add_to(m)


    if len(path_coordinates) > 1:
        folium.PolyLine(
            locations=path_coordinates,
            color="darkgreen",
            weight=2.5,
            opacity=0.8,
        ).add_to(m)

    return m._repr_html_()
