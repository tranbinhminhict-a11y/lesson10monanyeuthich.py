import streamlit as st  
appetizer = ['Gỏi cuốn', 'Chả giò', 'Nộm đu đủ', 'Bánh cuốn', 'Gỏi bò khô', 'Bánh bèo', 'Bánh bột lọc',
    'Bánh khọt', 'Bánh nậm', 'Gỏi ngó sen', 'Nem chua rán', 'Nem nướng Nha Trang', 'Bánh ướt thịt nướng',
    'Bắp xào tôm khô', 'Khoai tây chiên', 'Đậu hũ chiên sả', 'Cánh gà chiên nước mắm', 'Bò bía',
    'Xúc xích nướng', 'Trứng cút lộn xào me', 'Bánh hỏi thịt nướng', 'Gỏi hải sản', 'Bánh giò',
    'Chạo tôm', 'Bánh gối', 'Bánh ít trần', 'Bánh lọt mặn', 'Gỏi cá mai', 'Gỏi xoài tôm khô', 'Bánh căn']
main = ['Phở bò', 'Bún chả', 'Cơm tấm sườn', 'Bánh xèo', 'Cao lầu', 'Mì Quảng', 'Bún bò Huế',
    'Hủ tiếu Nam Vang', 'Bún riêu cua', 'Bún mắm', 'Bún thịt nướng', 'Cơm gà Hội An', 'Cơm chiên Dương Châu',
    'Bánh hỏi lòng heo', 'Cơm rang hải sản', 'Cháo lòng', 'Cháo cá lóc', 'Bún mọc', 'Bún cá Nha Trang',
    'Miến lươn', 'Cơm hến', 'Cơm niêu Sài Gòn', 'Lẩu Thái', 'Lẩu cá bớp', 'Lẩu mắm', 'Lẩu gà lá é',
    'Mì xào giòn', 'Bánh canh cua', 'Bánh canh Trảng Bàng', 'Hủ tiếu Sa Đéc']
dessert = ['Chè ba màu', 'Bánh flan', 'Chè đậu đỏ', 'Rau câu dừa', 'Bánh da lợn', 'Chè trôi nước',
    'Chè khúc bạch', 'Chè bưởi', 'Chè thái', 'Bánh chuối nướng', 'Bánh chuối hấp', 'Bánh khoai mì nướng',
    'Kem dừa', 'Kem chuối', 'Sương sáo hột é', 'Chè hạt sen long nhãn', 'Bánh tét chuối', 'Bánh cam',
    'Bánh tiêu', 'Bánh pía', 'Bánh ít lá gai', 'Bánh phu thê', 'Chè đậu xanh', 'Bánh bò hấp',
    'Chè thưng', 'Chè hột lựu', 'Bánh plan cốt dừa', 'Chè khoai môn', 'Chè sương sa hạt lựu', 'Chè sen tuyết nhĩ']
with st.form('Thực đơn yêu thích'):
    options1 = st.multiselect('Món khai vị ưa thích của bạn?', appetizer)
    options2 = st.multiselect('Món chính ưa thích của bạn?', main)
    options3 = st.multiselect('Món tráng miệng ưa thích của bạn?', dessert)
    submitted = st.form_submit_button('Submit')
if submitted:  
    st.write('🍽️ Các lựa chọn của bạn là:')

    st.write('1. Món khai vị:')  
    if len(options1) == 0:
        st.write('Bạn chưa chọn món khai vị')
    else:  
        for i in range(len(options1)):
            st.write(options1[i])

    st.write('2. Món chính:')
    if len(options2) == 0:
        st.write('Bạn chưa chọn món chính')
    else:
        for i in range(len(options2)):
            st.write(options2[i])

    st.write('3. Món tráng miệng:')
    if len(options3) == 0:
        st.write('Bạn chưa chọn món tráng miệng')
    else:
        for i in range(len(options3)):
            st.write(options3[i])
