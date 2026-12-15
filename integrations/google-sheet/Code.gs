// Panels for Purpose: website forms -> this Google Sheet
// Setup: in the sheet, Extensions -> Apps Script, replace everything with this file, Save.
// Then Deploy -> New deployment -> type "Web app" -> Execute as: Me, Who has access: Anyone -> Deploy.
// Copy the Web app URL into SUBMIT_URL on the website.

const EMAIL_ALERTS = true;  // also email each new submission to the Google account that owns this sheet

// One tab per kind of form
const TABS = {
  booking: "Bookings",
  prebooking: "Pre-bookings",
  city: "City requests",
  name: "Names on the van",
  postcards: "Ride-alongs",
  notify: "Notify me",
  nomination: "Nominations"
};
const HEADERS = ["Received", "Name", "Phone", "Email", "Address", "Services", "Price or deposit", "Full details", "Page"];

function doPost(e) {
  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const data = JSON.parse((e && e.postData && e.postData.contents) || "{}");
    let kind = String(data.kind || "other");
    let text = String(data.text || "");
    if (kind === "notify") {
      text = ["Notify me when the tour is near", "City: " + (data.city || ""), "Email: " + (data.email || ""),
              "Asked from: " + (data.stop || "")].join("\n");
    }
    if (kind === "booking" && /pre-booking/i.test(text.split("\n")[0])) kind = "prebooking";

    const lines = text.split("\n");
    const get = (...labels) => {
      for (const label of labels) {
        const hit = lines.find(l => l.indexOf(label + ":") === 0);
        if (hit) return hit.slice(label.length + 1).trim();
      }
      return "";
    };
    // Text from the website is never run as a formula
    const safe = v => (/^[=+\-@]/.test(String(v)) ? "'" + v : v);

    const ss = SpreadsheetApp.getActiveSpreadsheet();
    const tabName = TABS[kind] || "Other";
    const sheet = ss.getSheetByName(tabName) || ss.insertSheet(tabName);
    if (sheet.getLastRow() === 0) {
      sheet.appendRow(HEADERS);
      sheet.setFrozenRows(1);
      sheet.getRange(1, 1, 1, HEADERS.length).setFontWeight("bold");
    }
    sheet.appendRow([
      new Date(),
      kind === "name" ? get("From") : get("Name"),
      get("Phone"), get("Email"), get("Address", "City"),
      get("Services", "Interested in"), get("Price", "Deposit"),
      text, data.page || ""
    ].map(safe));

    if (EMAIL_ALERTS) {
      MailApp.sendEmail(Session.getEffectiveUser().getEmail(),
        "New " + tabName.replace(/s$/, "").toLowerCase() + " · Panels for Purpose", text);
    }
    return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
  } finally {
    lock.releaseLock();
  }
}

function doGet() {
  return ContentService.createTextOutput("Panels for Purpose form endpoint is running.");
}
