PHI_MOI_GIO = 4000
SUC_CHUA = 3
GIA_CO_BAN = {"xe_may": 3000, "o_to": 20000}
bai_xe = []
# mỗi xe: {"bien_so": ..., "loai": ..., "gio_vao": ...}

def gui_xe(bien_so, loai, gio_vao):
    if len(bai_xe) >= SUC_CHUA or loai not in GIA_CO_BAN:
        return False
    for xe in bai_xe:
        if xe["bien_so"] == bien_so:
            return False
    bai_xe.append({"bien_so": bien_so, "loai": loai, "gio_vao": gio_vao})
    return True

def xem_bai_xe():
    for xe in bai_xe:
        print(f"{xe['bien_so']} - {xe['loai']} - {xe['gio_vao']}")
    return SUC_CHUA - len(bai_xe)

def lay_xe(bien_so, gio_ra):
    for i, xe in enumerate(bai_xe):
        if xe["bien_so"] == bien_so:
            if gio_ra < xe["gio_vao"]:
                return -1
            so_gio = gio_ra - xe["gio_vao"]
            phi = GIA_CO_BAN[xe["loai"]]
            if so_gio > 2:
                phi += (so_gio - 2) * PHI_MOI_GIO
            bai_xe.pop(i)
            return phi
    return -1

if __name__ == "__main__":
    print("Quản lý nhà gửi xe")
    print(gui_xe("75A-12345", "o_to", 8))    # True
    print(gui_xe("75A-12345", "o_to", 9))    # False (trùng biển số)
    print(gui_xe("75B-11111", "xe_dap", 9))  # False (sai loại xe)
    print("Chỗ trống:", xem_bai_xe())
    print("Phí lấy xe:", lay_xe("75A-12345", 12))  # 20000 + 2*4000 = 28000
    print("Giờ ra < vào:", lay_xe("75A-12345", 5)) # -1