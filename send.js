// send.js
const nodemailer = require("nodemailer");
const fs = require("fs");

const raw = process.argv[2];
if (!raw) {
    console.error("❌ Không có dữ liệu truyền vào");
    process.exit(1);
}

const data = JSON.parse(raw);

// ===== EMAIL TEMPLATE =====
const templateHTML = fs.readFileSync("template.html", "utf8");
const signatureHTML = fs.readFileSync("signature.html", "utf8");

const html = templateHTML
    .replace(/{{username}}/g, data.username)
    .replace(/{{password}}/g, data.password)
    .replace(/{{id}}/g, data.id)
    .replace(/{{signature}}/g, signatureHTML);

// ===== SMTP =====
const transporter = nodemailer.createTransport({
    service: "gmail",
    auth: {
        user: "farm01.alobo@gmail.com",
        pass: "advb venq ttwz yasb"
    }
});

// ===== SEND =====
async function sendMail() {
    try {
        await transporter.sendMail({
            from: '"ALOBO" <farm01.alobo@gmail.com>',
            to: data.sendTo,
            cc: [
                "bangiao.alobo@gmail.com",
                data.ccExtra
            ].filter(Boolean),
            subject: `[ALOBO] Xác nhận kích hoạt tài khoản thành công - ${data.tenSan}`,
            html,
            attachments: [
                {
                    filename: data.filename,
                    path: data.path
                },
                {
                    filename: "QR_Xé vé_Đặt sân.png",
                    path: "sport_568.png"
                }
            ]
        });

        console.log("✅ Gửi mail thành công");
    } catch (err) {
        console.error("❌ Lỗi gửi mail:", err);
    }
}

sendMail();
