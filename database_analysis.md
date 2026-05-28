# Database Index Analysis for `database.bin`

- **Source Binary File:** `D:\Scout Personal Site\Polygot\engine\database.bin`
- **Binary File Size:** `728538 bytes` (711.46 KB)
- **Total Records Extracted:** `334`

## Summary of Indexed Files

| File Path | Number of Chunks | Chunks Details |
| --- | --- | --- |
| `client\shared\auth.js` | 1 | [Go to section](#clientsharedauthjs) |
| `client\shared\file-manager.js` | 1 | [Go to section](#clientsharedfile-managerjs) |
| `client\shared\i18n.js` | 2 | [Go to section](#clientsharedi18njs) |
| `client\shared\login_handler.js` | 2 | [Go to section](#clientsharedlogin_handlerjs) |
| `client\shared\style.css` | 5 | [Go to section](#clientsharedstylecss) |
| `client\shared\theme.js` | 1 | [Go to section](#clientsharedthemejs) |
| `client\shared\ui-utils.js` | 1 | [Go to section](#clientsharedui-utilsjs) |
| `client\shared\view-3d.css` | 2 | [Go to section](#clientsharedview-3dcss) |
| `client\shared\view-3d.js` | 1 | [Go to section](#clientsharedview-3djs) |
| `ecosystem.config.js` | 1 | [Go to section](#ecosystemconfigjs) |
| `routes.js` | 1 | [Go to section](#routesjs) |
| `scratch\alter_table.js` | 2 | [Go to section](#scratchalter_tablejs) |
| `scratch\check_bucket.js` | 1 | [Go to section](#scratchcheck_bucketjs) |
| `scratch\check_case_13.js` | 2 | [Go to section](#scratchcheck_case_13js) |
| `scratch\check_format.js` | 2 | [Go to section](#scratchcheck_formatjs) |
| `scratch\test_dates.js` | 2 | [Go to section](#scratchtest_datesjs) |
| `scratch\test_query.js` | 1 | [Go to section](#scratchtest_queryjs) |
| `scratch\upload_real_stl.js` | 1 | [Go to section](#scratchupload_real_stljs) |
| `scratch\upload_test_stl.js` | 1 | [Go to section](#scratchupload_test_stljs) |
| `server\db.js` | 3 | [Go to section](#serverdbjs) |
| `server\features\audit\service.js` | 1 | [Go to section](#serverfeaturesauditservicejs) |
| `server\features\auth\auth.controller.js` | 1 | [Go to section](#serverfeaturesauthauthcontrollerjs) |
| `server\features\auth\auth.middleware.js` | 1 | [Go to section](#serverfeaturesauthauthmiddlewarejs) |
| `server\features\auth\routes.js` | 1 | [Go to section](#serverfeaturesauthroutesjs) |
| `server\features\auth\ui\index.html` | 5 | [Go to section](#serverfeaturesauthuiindexhtml) |
| `server\features\billing\routes.js` | 2 | [Go to section](#serverfeaturesbillingroutesjs) |
| `server\features\billing\ui\checkout.html` | 15 | [Go to section](#serverfeaturesbillinguicheckouthtml) |
| `server\features\billing\ui\dashboard.html` | 9 | [Go to section](#serverfeaturesbillinguidashboardhtml) |
| `server\features\case-engine\cases.controller.js` | 1 | [Go to section](#serverfeaturescase-enginecasescontrollerjs) |
| `server\features\case-engine\cases.service.js` | 1 | [Go to section](#serverfeaturescase-enginecasesservicejs) |
| `server\features\case-engine\routes.js` | 1 | [Go to section](#serverfeaturescase-engineroutesjs) |
| `server\features\chat-nexus\controller.js` | 1 | [Go to section](#serverfeatureschat-nexuscontrollerjs) |
| `server\features\chat-nexus\routes.js` | 1 | [Go to section](#serverfeatureschat-nexusroutesjs) |
| `server\features\chat-nexus\service.js` | 1 | [Go to section](#serverfeatureschat-nexusservicejs) |
| `server\features\clinical-intake\routes.js` | 1 | [Go to section](#serverfeaturesclinical-intakeroutesjs) |
| `server\features\clinical-intake\ui\index.html` | 21 | [Go to section](#serverfeaturesclinical-intakeuiindexhtml) |
| `server\features\command-center\admin.controller.js` | 1 | [Go to section](#serverfeaturescommand-centeradmincontrollerjs) |
| `server\features\command-center\routes.js` | 3 | [Go to section](#serverfeaturescommand-centerroutesjs) |
| `server\features\command-center\ui\analytics.html` | 26 | [Go to section](#serverfeaturescommand-centeruianalyticshtml) |
| `server\features\command-center\ui\index.html` | 47 | [Go to section](#serverfeaturescommand-centeruiindexhtml) |
| `server\features\design-studio\routes.js` | 1 | [Go to section](#serverfeaturesdesign-studioroutesjs) |
| `server\features\design-studio\ui\index.html` | 22 | [Go to section](#serverfeaturesdesign-studiouiindexhtml) |
| `server\features\landing\routes.js` | 1 | [Go to section](#serverfeatureslandingroutesjs) |
| `server\features\landing\ui\index.html` | 11 | [Go to section](#serverfeatureslandinguiindexhtml) |
| `server\features\public-gateway\public\about.html` | 11 | [Go to section](#serverfeaturespublic-gatewaypublicabouthtml) |
| `server\features\public-gateway\public\contact.html` | 7 | [Go to section](#serverfeaturespublic-gatewaypubliccontacthtml) |
| `server\features\public-gateway\public\index.html` | 4 | [Go to section](#serverfeaturespublic-gatewaypublicindexhtml) |
| `server\features\public-gateway\public\main.js` | 1 | [Go to section](#serverfeaturespublic-gatewaypublicmainjs) |
| `server\features\public-gateway\public\model-viewer.min.js` | 44 | [Go to section](#serverfeaturespublic-gatewaypublicmodel-viewerminjs) |
| `server\features\public-gateway\public\style.css` | 20 | [Go to section](#serverfeaturespublic-gatewaypublicstylecss) |
| `server\features\public-gateway\routes.js` | 3 | [Go to section](#serverfeaturespublic-gatewayroutesjs) |
| `server\features\settings\router.js` | 1 | [Go to section](#serverfeaturessettingsrouterjs) |
| `server\features\settings\ui\index.html` | 7 | [Go to section](#serverfeaturessettingsuiindexhtml) |
| `server\features\vault\controller.js` | 1 | [Go to section](#serverfeaturesvaultcontrollerjs) |
| `server\features\vault\routes.js` | 1 | [Go to section](#serverfeaturesvaultroutesjs) |
| `server\features\vault\service.js` | 2 | [Go to section](#serverfeaturesvaultservicejs) |
| `server\index.js` | 3 | [Go to section](#serverindexjs) |
| `server\kernel.js` | 1 | [Go to section](#serverkerneljs) |
| `tests\View3D_test.js` | 2 | [Go to section](#testsview3d_testjs) |
| `tests\clinical_workflow.test.js` | 4 | [Go to section](#testsclinical_workflowtestjs) |
| `tests\login.test.js` | 1 | [Go to section](#testslogintestjs) |
| `tests\migrate_db.js` | 1 | [Go to section](#testsmigrate_dbjs) |
| `tests\security.test.js` | 1 | [Go to section](#testssecuritytestjs) |
| `tests\seed_test_users.js` | 1 | [Go to section](#testsseed_test_usersjs) |
| `tests\test_big_upload.js` | 1 | [Go to section](#teststest_big_uploadjs) |
| `tests\upload.test.js` | 8 | [Go to section](#testsuploadtestjs) |
| `tests\verify_logins.js` | 1 | [Go to section](#testsverify_loginsjs) |

---

## Detailed Record List by File

### File: `client\shared\auth.js` <a name="clientsharedauthjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 3 | Block | `Auth` | `e0ad8987-b0e7-4965-07c8-827677e74a65` | 1056 | `const Auth = {   login: async (email, password) => {     const res = await fetch(`${API_URL}/auth/login`, {       method: 'POST',       headers: {...` |

### File: `client\shared\file-manager.js` <a name="clientsharedfile-managerjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 6 | Block | `FileManager` | `fa7f0c62-eaab-9555-d82b-2a841db8d000` | 11298 | `const FileManager = {     init: function() {         if (document.getElementById('file-manager-modal')) return;          const modalHTML = `...` |

### File: `client\shared\i18n.js` <a name="clientsharedi18njs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 6 | Block | `TRANSLATIONS` | `74353fc2-0939-d1cf-a1e6-6a9a33b63795` | 36802 | `const TRANSLATIONS = {     en: {         // Navigation         "nav_home": "Home",         "nav_products": "Products",         "nav_submit": "Sub...` |
| 631 | Class | `I18nManager` | `e480d41d-9d74-007c-784b-388b854995a0` | 1771 | `class I18nManager {     constructor() {         this.lang = localStorage.getItem('preferred_lang') || 'en';         this.init();     }      init...` |

### File: `client\shared\login_handler.js` <a name="clientsharedlogin_handlerjs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `a7732716-5295-669f-4692-74ab8d5da51f` | 1097 | `document.addEventListener('DOMContentLoaded', () => {     const loginForm = document.getElementById('login-form');     if (loginForm) {         log...` |
| 21 | ProceduralSegment | `Segment_L21` | `260fc7d8-b038-3f1f-6f17-56c4e6fc3ae6` | 121 | `});     } });` |

### File: `client\shared\style.css` <a name="clientsharedstylecss"></a>

Total chunks: **5**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `51e31817-a083-3135-4ff6-405b025dfce9` | 1118 | `:root {   /* 🦷 CAD Dental Studio - Light Medical Theme (Sun) */   --primary: #0047ab;   --primary-glow: rgba(0, 71, 171, 0.15);   --secondary: #00...` |
| 34 | ProceduralSegment | `Segment_L34` | `23d2c322-e797-02c4-e89a-7f1f8c6a446f` | 1090 | `--text: #f1f5f9;   --text-muted: #94a3b8;   --card-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37); }  * {   box-sizing: border-box;   margin: 0;   p...` |
| 77 | ProceduralSegment | `Segment_L77` | `0865ee9a-2d10-42d2-0ad8-98f330c36029` | 1100 | `background-clip: text;   -webkit-text-fill-color: transparent;   font-weight: 800; }  /* 🔘 Buttons */ .btn {   padding: 0.8rem 1.6rem;   borde...` |
| 130 | ProceduralSegment | `Segment_L130` | `4a35c380-be03-208f-971e-67ebe023296e` | 1114 | `font-weight: 800;   text-transform: uppercase; }  .badge-pending { background: rgba(245, 158, 11, 0.1); color: var(--warning); } .badge-assigned...` |
| 157 | ProceduralSegment | `Segment_L157` | `819c50ab-c76b-b03f-a3a4-8d72eab8e16e` | 373 | `}  /* 🧬 Inputs */ input, select, textarea {   background: var(--glass-bg);   color: var(--text);   border: 1px solid var(--glass-border);   tra...` |

### File: `client\shared\theme.js` <a name="clientsharedthemejs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 7 | Block | `Theme` | `7fdbba66-1990-4c14-d699-157053d7024c` | 1686 | `const Theme = {     init() {         console.log('Theme: Initializing...');         const savedTheme = localStorage.getItem('theme');         if (...` |

### File: `client\shared\ui-utils.js` <a name="clientsharedui-utilsjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 6 | Block | `UI` | `c664e884-0add-c96e-70d5-9c3834719351` | 3665 | `const UI = {     /**      * Show a premium toast notification      * @param {string} type - 'success' | 'error' | 'warning' | 'info'      * @param...` |

### File: `client\shared\view-3d.css` <a name="clientsharedview-3dcss"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `8e0df0a2-3f5f-49a8-975d-29be78220cc6` | 1098 | `/* 🦷 View3D Modular Styling */  .view3d-overlay {     position: fixed;     top: 0;     left: 0;     width: 100vw;     height: 100vh;     backg...` |
| 49 | ProceduralSegment | `Segment_L49` | `8ddc48e1-459a-d526-44cc-8579998446ce` | 1061 | `transform: rotate(90deg); }  .view3d-loader {     position: absolute;     display: flex;     flex-direction: column;     align-items: center;...` |

### File: `client\shared\view-3d.js` <a name="clientsharedview-3djs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 115 | Block | `material` | `9105e242-9f7a-59aa-5f14-267c6b3bceec` | 259 | `const material = new THREE.MeshPhongMaterial({                  color: 0xefead8,                  specular: 0x111111,                  shininess: 2...` |

### File: `ecosystem.config.js` <a name="ecosystemconfigjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `31a53a80-9cc6-4697-51d4-999f060eae3c` | 476 | `module.exports = {   apps: [     {       name: 'remote-dental-platform',       script: 'server/index.js',       instances: 1,       autorestart:...` |

### File: `routes.js` <a name="routesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 7 | Block | `brewLimiter` | `239738ac-aab0-bc00-3996-a696effc8802` | 541 | `const brewLimiter = rateLimit({     windowMs: 24 * 60 * 60 * 1000, // 24 hours     max: 10,     standardHeaders: true,     legacyHeaders: false,...` |

### File: `scratch\alter_table.js` <a name="scratchalter_tablejs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Block | `pool` | `92cf574c-bb96-e440-0487-28454317594f` | 182 | `const pool = new Pool({   connectionString: process.env.DATABASE_URL,   ssl: { rejectUnauthorized: false } });` |
| 10 | Function | `alterTable` | `495e0405-0569-9592-536b-81ec25ca8e2f` | 389 | `async function alterTable() {   try {     await pool.query('ALTER TABLE cases ADD COLUMN IF NOT EXISTS designer_price REAL DEFAULT 0;');     consol...` |

### File: `scratch\check_bucket.js` <a name="scratchcheck_bucketjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Function | `listFiles` | `7d408ad5-2587-36c3-a536-fa2c537e2271` | 916 | `async function listFiles() {     try {         const keyPath = path.join(__dirname, '../dental-sa-key.json');         const storage = new Storage({...` |

### File: `scratch\check_case_13.js` <a name="scratchcheck_case_13js"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 4 | Block | `pool` | `efce20e5-7c35-8e65-7d86-f013fa7a8479` | 184 | `const pool = new Pool({   connectionString: process.env.DATABASE_URL,   ssl: { rejectUnauthorized: false } });` |
| 10 | Function | `checkCase` | `9774df85-4d34-4c2c-c387-066604780a98` | 540 | `async function checkCase() {   try {     const res = await pool.query("SELECT id, status, price, type FROM cases WHERE id = 13");     console.log('...` |

### File: `scratch\check_format.js` <a name="scratchcheck_formatjs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 4 | Block | `pool` | `d16ad40e-f7ff-ee27-2d22-a830a18859ea` | 183 | `const pool = new Pool({   connectionString: process.env.DATABASE_URL,   ssl: { rejectUnauthorized: false } });` |
| 11 | Function | `checkDataFormat` | `69ad9a7a-4b0e-e02e-ccda-be27985458d5` | 674 | `async function checkDataFormat() {   try {     const res = await pool.query(`SELECT id, created_at, typeof(created_at) as type FROM cases LIMIT 5`);...` |

### File: `scratch\test_dates.js` <a name="scratchtest_datesjs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 4 | Block | `pool` | `53516c95-c012-d85a-89f7-2005a64cdf16` | 181 | `const pool = new Pool({   connectionString: process.env.DATABASE_URL,   ssl: { rejectUnauthorized: false } });` |
| 11 | Function | `testDateQuery` | `ae1803c4-c275-8314-d381-285c151effbe` | 755 | `async function testDateQuery() {   const year = 2026;   const month = 1; // January   const periodStart = `'${year}-${String(month).padStart(2,'0')...` |

### File: `scratch\test_query.js` <a name="scratchtest_queryjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 3 | Function | `test` | `cf3bff5b-6cb4-239a-21dd-2b57771341aa` | 805 | `async function test() {     console.log('Testing getAllCases query...');     const query = `SELECT c.*,           COALESCE(dentist.email, c.guest_e...` |

### File: `scratch\upload_real_stl.js` <a name="scratchupload_real_stljs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 6 | Function | `uploadUserSTL` | `839b174d-d802-3eeb-cbe7-a86c7e81689d` | 1233 | `async function uploadUserSTL() {     try {         const keyPath = path.join(__dirname, '../dental-sa-key.json');         const storage = new Stora...` |

### File: `scratch\upload_test_stl.js` <a name="scratchupload_test_stljs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Function | `uploadTestSTL` | `f45c7807-85af-2c6e-75c8-7c6a0477e26e` | 1149 | `async function uploadTestSTL() {     try {         const keyPath = path.join(__dirname, '../dental-sa-key.json');         const storage = new Stora...` |

### File: `server\db.js` <a name="serverdbjs"></a>

Total chunks: **3**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 11 | Block | `pool` | `8fbf0215-7010-e9af-249e-9b887a2fa90c` | 332 | `const pool = new Pool({   connectionString: process.env.DATABASE_URL,   ssl: {     rejectUnauthorized: false // Required for Supabase cloud connect...` |
| 24 | Block | `db` | `7e2da637-5349-e31b-9087-348a49e7e6a3` | 1409 | `const db = {   // Compatibility wrapper for db.run (INSERT/UPDATE/DELETE)   run: function(query, params, callback) {     const sql = bridgeQuery(qu...` |
| 71 | Function | `init` | `074b113c-698d-8b03-0276-20cbc2b28eb5` | 3735 | `const init = async () => {   // We skip initialization if the password is still the placeholder   if (process.env.DATABASE_URL.includes('[YOUR-PASSW...` |

### File: `server\features\audit\service.js` <a name="serverfeaturesauditservicejs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 8 | Block | `AuditService` | `1cf823ce-bd2d-bcd1-c876-c46f9e1a7c9c` | 1530 | `const AuditService = {     init: async () => {         try {             await db.query(`                 CREATE TABLE IF NOT EXISTS audit_logs (...` |

### File: `server\features\auth\auth.controller.js` <a name="serverfeaturesauthauthcontrollerjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Block | `AuthController` | `53e95b12-1d95-fa46-4df8-c012f5842214` | 1391 | `const AuthController = {   register: async (req, res) => {     const { email, password, role } = req.body;     try {       const hashedPassword =...` |

### File: `server\features\auth\auth.middleware.js` <a name="serverfeaturesauthauthmiddlewarejs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 3 | Function | `authMiddleware` | `97616b25-f47f-2005-df7d-45e65a36a6dd` | 741 | `const authMiddleware = (roles = []) => {   return (req, res, next) => {     const authHeader = req.headers.authorization;     if (!authHeader) retu...` |

### File: `server\features\auth\routes.js` <a name="serverfeaturesauthroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `3f9763e3-dada-a0df-fd26-7b1a5851008b` | 409 | `const express = require('express'); const router = express.Router(); const AuthController = require('./auth.controller');  // 🔑 API: Authenticatio...` |

### File: `server\features\auth\ui\index.html` <a name="serverfeaturesauthuiindexhtml"></a>

Total chunks: **5**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `227d9261-6c39-213f-7831-db33d9ba5026` | 1104 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 25 | ProceduralSegment | `Segment_L25` | `f7e0f93a-30e1-7425-af8d-eecdcf19a494` | 1132 | `--card-bg: white;             --text-main: #1a1f36;             --text-muted: #697386;             --input-bg: #f8faff;             --border-color...` |
| 54 | ProceduralSegment | `Segment_L54` | `03723137-799b-dd7d-2388-f21698764513` | 1111 | `background: var(--input-bg);             color: var(--text-main);             font-size: 0.95rem;             transition: all 0.3s;             ma...` |
| 87 | ProceduralSegment | `Segment_L87` | `b1606349-8db9-1a7d-9f7e-82efb71b6c7c` | 1139 | `align-items: center;             justify-content: center;             transition: all 0.3s;         }     </style> </head> <body>     <div clas...` |
| 106 | ProceduralSegment | `Segment_L106` | `bbdcf5ff-fefa-6b9a-22f0-905fb0c59c76` | 933 | `</div>             <div class="form-group">                 <label data-i18n="auth_label_pass">Password</label>                 <input type="passwo...` |

### File: `server\features\billing\routes.js` <a name="serverfeaturesbillingroutesjs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `8a7ebd34-d862-a690-8407-040a92d7b853` | 1145 | `const express = require('express'); const router = express.Router(); const path = require('path'); const db = require('../../db');  // Serve the...` |
| 30 | ProceduralSegment | `Segment_L30` | `071dd069-ed7c-6e33-7fdc-7f82773a0725` | 952 | `// 1. Update the case billing status     db.run("UPDATE cases SET billing_status = 'paid' WHERE id = ?", [caseId], function(err) {         if (err)...` |

### File: `server\features\billing\ui\checkout.html` <a name="serverfeaturesbillinguicheckouthtml"></a>

Total chunks: **15**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `cab9237f-4339-7d9d-826f-b93dc6b9f9eb` | 1136 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 29 | ProceduralSegment | `Segment_L29` | `83a3bcca-9e6d-5944-c235-495de9b9e795` | 1183 | `width: 100%;             max-width: 900px;             overflow: hidden;         }          /* Left Pane: Summary */         .summary-pane {...` |
| 65 | ProceduralSegment | `Segment_L65` | `d885b440-1e94-6bb9-bdcc-844d2d84d505` | 1127 | `.price-block {             margin-top: auto;             background: var(--bg);             padding: 1.5rem;             border-radius: 1rem;...` |
| 90 | ProceduralSegment | `Segment_L90` | `6403e282-8044-c072-83a9-7c60e4f6459a` | 1140 | `.form-group input {             background: var(--glass-bg);             border: 1px solid var(--glass-border);             padding: 1rem;...` |
| 125 | ProceduralSegment | `Segment_L125` | `d333139f-a86a-c1ca-c4fe-99d12f288098` | 1129 | `cursor: pointer;             z-index: 100;         }      </style> </head> <body>     <div class="checkout-container" style="position: relative...` |
| 147 | ProceduralSegment | `Segment_L147` | `608d8604-08cb-e055-9911-dc72c9813ec1` | 1122 | `<div style="margin-left:auto; width:12px; height:12px; border-radius:50%; border:2px solid var(--text-muted);"></div>             </div>...` |
| 163 | ProceduralSegment | `Segment_L163` | `a86b8249-a96e-234b-e818-a5e8e637bd02` | 1125 | `</div>         </div>          <!-- Right Pane -->         <div class="form-pane">             <h1 data-i18n="ch_payment_title">Payment</h1>...` |
| 184 | ProceduralSegment | `Segment_L184` | `a3feadd5-06fa-bb29-ecb0-9780bcb10240` | 1116 | `</div>                     <div class="form-group">                         <label data-i18n="ch_cvv">CVV</label>                         <input ty...` |
| 197 | ProceduralSegment | `Segment_L197` | `efb7b08e-aa10-a0b6-f6b6-6e372c12bba6` | 1205 | `TR12 3456 7890 1234 5678 90                 </div>                 <button class="btn-pay" id="btn-pay-iban" style="width:100%;" data-i18n="ch_iban_...` |
| 209 | ProceduralSegment | `Segment_L209` | `3d656bbd-1bb6-bccc-174d-8b3ddc5aff85` | 1130 | `</div>              <div id="status-msg" style="display:none; text-align:center; padding:1rem; border-radius:0.5rem; font-weight:600; margin-top:1re...` |
| 234 | ProceduralSegment | `Segment_L234` | `7b3ee6df-4a9e-20bb-9811-33a737f271bd` | 1148 | `activeEl.classList.add('active');             activeEl.querySelector('div').style.background = 'var(--primary)';             activeEl.querySelector(...` |
| 257 | ProceduralSegment | `Segment_L257` | `2b76167f-bc04-c3ab-b882-bfb74701b0c6` | 1169 | `document.getElementById('case-unlock-text').innerText = window.i18n.t('ch_unlock_msg').replace('{id}', data.id);                                  //...` |
| 280 | ProceduralSegment | `Segment_L280` | `210b62a4-878c-376e-2751-c9459638b754` | 1145 | `method: 'POST',                     headers: { 'Content-Type': 'application/json' },                     body: JSON.stringify({...` |
| 303 | ProceduralSegment | `Segment_L303` | `e0e7ae79-18b4-264f-3c15-e565fbf55916` | 1198 | `btn.innerText = 'Try Again';             }         }          function showStatus(msg, type) {             const el = document.getElementById('st...` |
| 328 | ProceduralSegment | `Segment_L328` | `3c986cfd-5d8f-57f6-9f92-70b1c21ae7e4` | 676 | `document.getElementById('method-iban').addEventListener('click', function() { selectMethod('iban'); });             document.getElementById('method-w...` |

### File: `server\features\billing\ui\dashboard.html` <a name="serverfeaturesbillinguidashboardhtml"></a>

Total chunks: **9**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `19f7c80f-8980-0040-5108-8cdf263bec31` | 1203 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 20 | ProceduralSegment | `Segment_L20` | `260c027a-e08a-bf31-af72-10d21f444112` | 1332 | `.back-link:hover { color: var(--primary); }         .case-list { width: 100%; border-collapse: collapse; }         th { text-align: left; padding: 1...` |
| 36 | ProceduralSegment | `Segment_L36` | `16d1982c-1aca-da28-5598-5957ed1655c3` | 1149 | `</div>         </header>          <div class="medical-glass" style="padding: 2rem; margin-bottom: 2rem;">             <h2 style="font-size: 1.3rem...` |
| 56 | ProceduralSegment | `Segment_L56` | `e415f1be-166e-951c-9852-e2db6ab66b7a` | 1149 | `<h2 style="font-size: 1.3rem; margin-bottom: 2rem; color: var(--success);" data-i18n="bl_history">🧾 Payment History</h2>             <table class="ca...` |
| 78 | ProceduralSegment | `Segment_L78` | `8d134f45-6c6e-62bd-f338-3cc95a4117d1` | 1164 | `if (!user || (user.role !== 'dentist' && user.role !== 'admin')) { window.location.href = '/'; return; }                          // Enforce English...` |
| 100 | ProceduralSegment | `Segment_L100` | `e1583340-6737-824f-f32c-4b6fee2064a0` | 1184 | `if (event.data.type === 'CHECKOUT_SUCCESS') {                     fetchInvoices();                 }             });         });          async...` |
| 122 | ProceduralSegment | `Segment_L122` | `f0fbb9e7-546f-1a11-261f-348aab7a8e4d` | 1140 | `<td style="font-weight:700;">$${(c.price || 150).toFixed(2)}</td>                         <td style="display:flex;gap:0.5rem;">...` |
| 130 | ProceduralSegment | `Segment_L130` | `fd571b38-fa81-0ef7-dc23-4b6453a12fe5` | 1198 | `const paidTbody = document.getElementById('paid-tbody');                 paidTbody.innerHTML = paidCases.map(c => `                     <tr>...` |
| 142 | ProceduralSegment | `Segment_L142` | `eac748c4-c716-0906-d441-db4a50fd4756` | 463 | `} catch (err) {                 console.error('Error fetching invoices:', err);                 document.getElementById('unpaid-tbody').innerHTML =...` |

### File: `server\features\case-engine\cases.controller.js` <a name="serverfeaturescase-enginecasescontrollerjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 9 | Block | `CaseController` | `2605571c-2f32-ac5c-3c2a-affcf4d9ce8d` | 3176 | `const CaseController = {   // Clinical Step 1: Intake (Dentist)   createCase: (req, res) => {     const { dentist_id, type, instructions, price, st...` |

### File: `server\features\case-engine\cases.service.js` <a name="serverfeaturescase-enginecasesservicejs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 7 | Block | `CaseService` | `cd92d0d3-eee8-e1e6-344b-65e0b7491d7e` | 2035 | `const CaseService = {   // Clinical Step Transitions   transition: (caseId, newStatus, currentUserId, currentUserRole, callback) => {     // Valid...` |

### File: `server\features\case-engine\routes.js` <a name="serverfeaturescase-engineroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `84e0ae79-8686-1917-dc8a-8e7590153f40` | 680 | `const express = require('express'); const router = express.Router(); const CaseController = require('./cases.controller'); const authMiddleware = r...` |

### File: `server\features\chat-nexus\controller.js` <a name="serverfeatureschat-nexuscontrollerjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 7 | Block | `ChatController` | `3df27f74-3418-d927-ee9c-2d6ed199ef33` | 898 | `const ChatController = {   // Retrieve the filtered audit trail   getThread: (req, res) => {     const { caseId } = req.params;     const { id, ro...` |

### File: `server\features\chat-nexus\routes.js` <a name="serverfeatureschat-nexusroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `54a8c2ce-cc42-d023-3b2f-6eb09eb41ab1` | 526 | `const express = require('express'); const router = express.Router(); const ChatController = require('./controller'); const authMiddleware = require...` |

### File: `server\features\chat-nexus\service.js` <a name="serverfeatureschat-nexusservicejs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 8 | Block | `ChatService` | `6917e417-b6e4-5d95-2c82-273119a72a02` | 3274 | `const ChatService = {   // Retrieve the filtered clinical audit trail based on viewer role and identity   getThread: (caseId, viewerId, viewerRole,...` |

### File: `server\features\clinical-intake\routes.js` <a name="serverfeaturesclinical-intakeroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `7f618bf9-0bca-8387-bd09-ae9fdddffde2` | 835 | `const express = require('express'); const router = express.Router(); const path = require('path'); const authMiddleware = require('../auth/auth.mid...` |

### File: `server\features\clinical-intake\ui\index.html` <a name="serverfeaturesclinical-intakeuiindexhtml"></a>

Total chunks: **21**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `a8f7d69a-ccc3-73ef-9152-9d67c75663d8` | 1114 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 20 | ProceduralSegment | `Segment_L20` | `f0de69d0-dc45-686a-bd5e-97c37f8c3ee5` | 1220 | `.action-bar { display: flex; justify-content: flex-end; margin-bottom: 2rem; }         .case-list { width: 100%; border-collapse: collapse; }...` |
| 35 | ProceduralSegment | `Segment_L35` | `a862d280-aa9b-357f-3134-8ef43d443f36` | 1131 | `<p style="font-size: 0.85rem; color: var(--text-muted);" data-i18n="ci_subtitle">Clinical Upload & Case Tracking Portal</p>             </div>...` |
| 49 | ProceduralSegment | `Segment_L49` | `9a1f0104-016d-26ec-8d8d-124cf9846ce6` | 1199 | `<table class="case-list">                 <thead>                     <tr>                         <th data-i18n="ci_th_id">Case ID</th>...` |
| 68 | ProceduralSegment | `Segment_L68` | `15b54240-ab6c-ee6b-4243-7c99660fcb95` | 1185 | `<div style="padding: 1.5rem; border-bottom: 1px solid var(--glass-border); display: flex; justify-content: space-between; align-items: center;">...` |
| 79 | ProceduralSegment | `Segment_L79` | `846c1d02-9f3d-53cf-2998-7fd5c412c2c9` | 1116 | `</div>         </div>     </div>      <!-- 🧬 Intake Modal -->     <div id="intake-modal" style="display: none; position: fixed; inset: 0; backgro...` |
| 93 | ProceduralSegment | `Segment_L93` | `f53d6af1-8480-df2d-5ad0-5ae190e03b7c` | 1122 | `<label style="display: block; font-size: 0.75rem; color: var(--text-muted); margin-bottom: 0.5rem; text-transform: uppercase; font-weight: 700;" data-...` |
| 99 | ProceduralSegment | `Segment_L99` | `b580b42a-5201-3902-5f37-26291517bd4a` | 1160 | `<div id="intake-file-list" style="margin-top: 0.5rem; display: flex; flex-direction: column; gap: 0.3rem;"></div>                 </div>...` |
| 110 | ProceduralSegment | `Segment_L110` | `b58024bb-9e5f-00c8-5d76-3822b0be233f` | 1219 | `</div>             </div>         </div>     </div>      <input type="file" id="intake-file-input" style="display: none;" accept=".stl,.zip,.png,...` |
| 134 | ProceduralSegment | `Segment_L134` | `dbde19b2-bfec-1aca-52ca-a1893245e4b3` | 1162 | `document.getElementById('btn-close-chat').addEventListener('click', closeChat);             document.getElementById('btn-send-chat').addEventListener...` |
| 151 | ProceduralSegment | `Segment_L151` | `90714885-33f0-fe88-4cff-4f7a0af523ca` | 1184 | `window.location.href = `/billing/checkout?caseId=${caseId}&returnTo=/dentist`;         }          async function fetchCases() {             try {...` |
| 168 | ProceduralSegment | `Segment_L168` | `2de8c10f-0367-ad91-40de-1f841af31c7d` | 1221 | `if (c.status === 'Completed' && c.billing_status !== 'paid') {                         actionsHtml = `<button class="btn btn-pay" data-case-id="${c.i...` |
| 181 | ProceduralSegment | `Segment_L181` | `95f8203d-945f-b823-141f-014106ac6650` | 1159 | `${actionsHtml}                         </td>                     </tr>                     `;                 }).join('');                 if(!ca...` |
| 201 | ProceduralSegment | `Segment_L201` | `26fb83ee-790c-cced-0fad-a85c05933bd8` | 1135 | `selectedIntakeFiles = [];             intakeFileList.innerHTML = '';             btnAddIntakeFiles.textContent = '+ Add Clinical Scans';         }...` |
| 223 | ProceduralSegment | `Segment_L223` | `07cff20f-2475-4415-ff94-fe2308d3257c` | 1127 | `item.style = 'display: flex; justify-content: space-between; align-items: center; background: var(--glass-bg); border: 1px solid var(--glass-border);...` |
| 238 | ProceduralSegment | `Segment_L238` | `d546affc-86b6-2745-2924-731a3fa3ce12` | 1186 | `selectedIntakeFiles.forEach((f, index) => {                     const item = document.createElement('div');                     item.style = 'displa...` |
| 251 | ProceduralSegment | `Segment_L251` | `0cc63f27-dbd4-681f-365e-b9b728569869` | 1145 | `if (selectedIntakeFiles.length === 0) { UI.showNotification('warning', "Please attach at least one clinical scan."); return; }              const in...` |
| 270 | ProceduralSegment | `Segment_L270` | `ad1ea5c0-d4fc-05cd-e918-1ed3ec064b2f` | 1118 | `});                  statusText.innerText = "Uploading to Cloud...";                 progress.style.width = "50%";                  const uploadR...` |
| 292 | ProceduralSegment | `Segment_L292` | `c44c6f8c-e49e-b5db-00a9-d79a5534264a` | 1182 | `});                  if (caseRes.ok) {                         progress.style.width = "100%";                         statusText.innerText = "Succ...` |
| 314 | ProceduralSegment | `Segment_L314` | `d7a75816-a76f-25d0-c849-c21047a09dd6` | 1140 | `const messages = await res.json();             const container = document.getElementById('chat-messages');                          container.inner...` |
| 332 | ProceduralSegment | `Segment_L332` | `26ca4e66-055a-94b1-9f3c-7dd30a6f5960` | 581 | `method: 'POST',                 headers: Auth.getHeaders(),                 body: JSON.stringify({                      case_id: activeCaseId,...` |

### File: `server\features\command-center\admin.controller.js` <a name="serverfeaturescommand-centeradmincontrollerjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 9 | Block | `AdminController` | `fbb0df82-bdaf-ca37-1c21-9416627b9855` | 18574 | `const AdminController = {    // ─── User Management ───────────────────────────────────────    getUsers: (req, res) => {     db.all("SELECT id, e...` |

### File: `server\features\command-center\routes.js` <a name="serverfeaturescommand-centerroutesjs"></a>

Total chunks: **3**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `316e2a1f-372f-ac87-3f57-fefd31aca5e2` | 1155 | `const express = require('express'); const router = express.Router(); const path = require('path'); const AdminController = require('./admin.control...` |
| 26 | ProceduralSegment | `Segment_L26` | `d7ff015b-357e-0dca-c5b7-822154aef95a` | 1144 | `router.patch('/cases/:id/assign', auth(['admin']), AdminController.assignCase); router.patch('/cases/:id/price', auth(['admin']), AdminController.upd...` |
| 43 | ProceduralSegment | `Segment_L43` | `55363d7d-1cb5-2ff1-577d-7422d1cb458e` | 280 | `router.get('/designers', auth(['admin']), AdminController.getDesigners); router.get('/dentists', auth(['admin']), AdminController.getDentists);  mo...` |

### File: `server\features\command-center\ui\analytics.html` <a name="serverfeaturescommand-centeruianalyticshtml"></a>

Total chunks: **26**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `4e29c30c-d172-6cc0-e63a-b3fa5fb423d9` | 1242 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 21 | ProceduralSegment | `Segment_L21` | `ae53088f-959c-6906-8fc0-f406c959235a` | 1164 | `.stat-card:hover { border-color: var(--primary); background: var(--primary-glow); }         .stat-card .val { font-size: 2.2rem; font-weight: 800; co...` |
| 36 | ProceduralSegment | `Segment_L36` | `cc520314-b993-022e-56ab-03e29ce83492` | 1118 | `background: var(--glass-bg); border: 1px solid var(--glass-border);             border-radius: 0.8rem; padding: 0.8rem 1.2rem;             margin-bo...` |
| 51 | ProceduralSegment | `Segment_L51` | `9b9c4e04-757a-03b5-6e97-2551f562f34e` | 1155 | `font-size: 0.75rem; cursor: pointer; margin-left: auto;         }          /* Export */         .export-bar { display: flex; gap: 0.6rem; margin-t...` |
| 71 | ProceduralSegment | `Segment_L71` | `be3ce722-260b-c868-7a39-cdcf56e71194` | 1123 | `<div>             <h1 class="gradient-text" style="font-family: 'Outfit', sans-serif; font-size: 1.8rem; margin: 0;" data-i18n="ah_title">📊 Intellige...` |
| 84 | ProceduralSegment | `Segment_L84` | `45feb048-e658-379e-a741-5437e7931d8f` | 1131 | `<button class="month-btn" data-month="1" data-i18n="m_1">Jan</button>         <button class="month-btn" data-month="2" data-i18n="m_2">Feb</button>...` |
| 97 | ProceduralSegment | `Segment_L97` | `3c354019-22c6-69b6-15fe-6300e1290cfe` | 1133 | `</div>      <!-- 📊 Case Overview (All-time totals) -->     <h2 id="section-title" style="font-size: 0.7rem; text-transform: uppercase; color: var(-...` |
| 110 | ProceduralSegment | `Segment_L110` | `2aa09e8e-d263-78b9-5c41-0010605da76c` | 1132 | `<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 2rem;">                 <div>                     <h2 data-i18n="ah_id_title">👥 Iden...` |
| 125 | ProceduralSegment | `Segment_L125` | `888958c2-c29c-4886-6a32-074b0206e7a2` | 1146 | `<tr><td>Revisions</td><td style="text-align: right; font-weight: 700; color: var(--danger);" id="v-revisions">0</td></tr>...` |
| 140 | ProceduralSegment | `Segment_L140` | `987a9c4f-fa74-7761-c758-b76cbe8685c5` | 1177 | `</table>     </div>      <!-- 💰 Financial Ledger -->     <div class="card" id="financial-card" style="margin-bottom: 1.5rem; display: none;">...` |
| 156 | ProceduralSegment | `Segment_L156` | `e69c13e4-01ca-2b23-3ab1-dead0a99c073` | 1196 | `<div class="stat-value" id="fin-admin-payouts" style="color: var(--danger);">$0.00</div>                 </div>             </div>...` |
| 175 | ProceduralSegment | `Segment_L175` | `aa94a236-5f1b-3bb5-4639-8fb3fe5d6c4b` | 1154 | `<div class="stat-title" data-i18n="ah_label_earnings">Monthly Earnings</div>                 <div class="stat-value" id="fin-designer-total" style="c...` |
| 189 | ProceduralSegment | `Segment_L189` | `ac2e8ef7-c31c-eed6-fea1-2c6b855dbc92` | 1130 | `</div>             <p style="font-size: 0.8rem; color: var(--text-muted);" data-i18n="ah_billed_desc">Total billing for cases processed in this perio...` |
| 206 | ProceduralSegment | `Segment_L206` | `c8882678-a508-fb64-570e-4d4c7b1cfa39` | 1127 | `let currentMonth = new Date().getMonth() + 1; let currentYear  = new Date().getFullYear(); let currentRole  = null;  // Build year dropdown (curre...` |
| 235 | ProceduralSegment | `Segment_L235` | `d1fc9f46-3dab-05ea-0b5e-6dede0b2a168` | 1117 | `syncIntelligence(); });  async function syncIntelligence(month = null, year = null) {     if (month) currentMonth = month;     if (year)  current...` |
| 262 | ProceduralSegment | `Segment_L262` | `2ee42d61-b7d0-51b6-73bb-9ef003464aa6` | 1128 | `window.i18n.apply();          // Top stat cards (all-time)         document.getElementById('v-total').textContent     = d.total || 0;         docu...` |
| 280 | ProceduralSegment | `Segment_L280` | `3c9f124d-29c4-5309-fafe-0894e0a24764` | 1141 | `document.getElementById('v-leads').textContent      = d.newLeads || 0;             document.getElementById('v-mix-count').textContent  = d.mix ? d.mi...` |
| 301 | ProceduralSegment | `Segment_L301` | `935976fe-bfbb-6010-b36b-a67a4ec38485` | 1135 | `grandCost += costNum;                  let finLabel = '';                 if (d.role === 'admin') {                     const revStr = revNum.toLo...` |
| 313 | ProceduralSegment | `Segment_L313` | `33071e0b-11b3-211a-083a-f1670c99fa38` | 1154 | `finLabel = `<span style="font-size: 0.75rem; color: var(--success);">$${spendStr}</span>`;                 }                  return `<tr>...` |
| 328 | ProceduralSegment | `Segment_L328` | `e768b267-68a7-ab61-edea-3896ecb3a550` | 1174 | `else if (d.role === 'designer') gFin = `$${gCostStr}`;             else gFin = `$${gRevStr}`;              const totalRow = `                 <tr...` |
| 345 | ProceduralSegment | `Segment_L345` | `6a6fce76-4eec-b0d1-1668-f4896509c04e` | 1192 | `// Role labels for dentist/designer         if (d.role === 'dentist') {             document.getElementById('section-title').innerText = window.i18n...` |
| 357 | ProceduralSegment | `Segment_L357` | `f159a6fe-adb7-a3fc-674a-2cad3d8db23f` | 1126 | `}          // Populate Financial Ledger         const fCard = document.getElementById('financial-card');         if (d.financials) {...` |
| 373 | ProceduralSegment | `Segment_L373` | `ac97fbca-15a0-7e38-86c9-ed442a96db27` | 1244 | `const desTable = document.querySelector('#fin-designer-table tbody');                 desTable.innerHTML = d.financials.designerBreakdown.length ? d....` |
| 386 | ProceduralSegment | `Segment_L386` | `2c322877-307f-4876-6219-c0919886e222` | 1117 | `).join('') : '<tr><td colspan="4" class="empty-state">No cases for this period.</td></tr>';              } else if (d.role === 'dentist') {...` |
| 408 | ProceduralSegment | `Segment_L408` | `cdef1d30-aebc-fee8-5972-8b7ec5b4129e` | 1127 | `const data = await fetch('/admin/cases', { headers: Auth.getHeaders() }).then(r => r.json());         exportToCSV(data, `cases_${MONTHS[currentMonth-...` |
| 425 | ProceduralSegment | `Segment_L425` | `6aa696b2-9426-05d0-5783-4a9f97ce5502` | 484 | `const csv = "data:text/csv;charset=utf-8," + headers + "\n" + rows.join("\n");     const link = document.createElement("a");     link.setAttribute("...` |

### File: `server\features\command-center\ui\index.html` <a name="serverfeaturescommand-centeruiindexhtml"></a>

Total chunks: **47**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `d9b30a66-87ee-b3af-bc9a-5628c6ab6966` | 1131 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 19 | ProceduralSegment | `Segment_L19` | `11862395-f756-5d40-5875-f155bbef5e47` | 1144 | `.title-block p { font-size: 0.8rem; color: var(--text-muted); margin-top: 0.2rem; }         .back-link { color: var(--text-muted); text-decoration: n...` |
| 29 | ProceduralSegment | `Segment_L29` | `8fdc5ef6-b497-8ae7-7809-11e2391ca084` | 1200 | `.card h2 { font-size: 1rem; font-weight: 700; margin-bottom: 1.2rem; color: var(--primary); }         table { width: 100%; border-collapse: collapse;...` |
| 39 | ProceduralSegment | `Segment_L39` | `b8f1fccf-bda9-8c53-1c96-e86ad438ee14` | 1117 | `/* 📈 Integrated Intel Frame */         .intel-frame { width: 100%; height: 900px; border: none; border-radius: 1rem; overflow: hidden; background: tr...` |
| 54 | ProceduralSegment | `Segment_L54` | `3c1260be-5c8f-97f1-a834-a3446cd2f6ac` | 1204 | `<h1 class="gradient-text">🕹️ Command Center</h1>                 <p>Unified Control Plane · Port 8080 · Fractal V2</p>             </div>         <...` |
| 73 | ProceduralSegment | `Segment_L73` | `dc14d3ee-9cb0-6fdf-2e63-85ad6bfd19bd` | 1210 | `<button class="tab" id="tab-all-cases-btn" data-tab="all-cases">🗂️ All Cases</button>         <button class="tab" id="tab-users-btn" data-tab="users"...` |
| 89 | ProceduralSegment | `Segment_L89` | `f25ddd1d-6c76-fde3-618d-65e2ef6e2190` | 1361 | `<tbody id="qc-tbody"><tr><td colspan="5" class="empty-state">Monitoring QA status...</td></tr></tbody></table>         </div>     </div>      <!--...` |
| 108 | ProceduralSegment | `Segment_L108` | `12416346-9c7a-db56-b097-237ed31fc420` | 1211 | `<div style="flex: 1;"><label style="display: block; font-size: 0.75rem; color: var(--text-muted); margin-bottom: 0.3rem;">Password</label><input type=...` |
| 117 | ProceduralSegment | `Segment_L117` | `170f86c1-e58d-fd58-7e6c-ae849dfe07ec` | 1165 | `</div>         </div>         <div class="card">             <h2>👥 Force & Identity Registry</h2>             <table id="users-table"><thead><tr><...` |
| 135 | ProceduralSegment | `Segment_L135` | `c953a4e5-e789-e80d-22b9-423fe50e11b4` | 1154 | `<div class="period-bar-intel" style="display: flex; gap: 0.3rem; background: var(--glass-bg); padding: 0.4rem 0.8rem; border-radius: 0.8rem; border: 1...` |
| 147 | ProceduralSegment | `Segment_L147` | `8a2c1ad1-2305-243b-7f50-f9ff2ba620c3` | 1233 | `<button class="adv-month-btn" data-month="12">Dec</button>                 <select class="year-select-sync" style="background: none; border: none; co...` |
| 162 | ProceduralSegment | `Segment_L162` | `f2ab2424-6c38-e581-9813-27ce6adbd99e` | 1326 | `<button class="adv-month-btn" data-month="1">Jan</button>                         <button class="adv-month-btn" data-month="2">Feb</button>...` |
| 175 | ProceduralSegment | `Segment_L175` | `8053edf5-b07e-5034-79aa-3b4e109d52a7` | 1115 | `</div>                 </div>                 <input type="text" id="search-advanced" placeholder="Search by ID or Dentist..." style="max-width: 300...` |
| 197 | ProceduralSegment | `Segment_L197` | `4810bb0b-62ea-4eee-23bc-f37c9d88dc97` | 1122 | `</div>      <style>         .excel-grid td { padding: 0.4rem 0.6rem !important; border: 1px solid var(--glass-border) !important; font-size: 0.75re...` |
| 209 | ProceduralSegment | `Segment_L209` | `a01cbc97-1e1c-6266-a7e5-85db361d2ff9` | 1116 | `<!-- 🛰️ Chat Nexus (Global Overlay Drawer) -->     <div id="chat-drawer" style="position: fixed; right: -400px; top: 0; width: 400px; height: 100vh;...` |
| 218 | ProceduralSegment | `Segment_L218` | `4eb8a954-236f-bc6a-99f8-4ffcb5b03dfd` | 1160 | `</div>                  <!-- 🎭 Admin Channel Selector -->         <div style="display: flex; background: var(--bg); padding: 0.3rem; margin: 1rem;...` |
| 230 | ProceduralSegment | `Segment_L230` | `a5c4aa30-d680-9889-84d0-047b46dd7ce7` | 1207 | `<input type="text" id="chat-input" placeholder="Message..." style="flex: 1; padding: 0.8rem; border-radius: 0.5rem; background: var(--bg); border: 1px...` |
| 241 | ProceduralSegment | `Segment_L241` | `b4fb45fe-37e5-3b69-4e58-3648685421cf` | 1142 | `<h2 id="modal-title" style="font-size:1.6rem; margin-bottom:1rem; color:var(--text); font-family: 'Outfit', sans-serif; font-weight: 700;">Confirm Act...` |
| 255 | ProceduralSegment | `Segment_L255` | `c60881b0-21cf-6a0b-efb9-6e16de8a4d39` | 1117 | `const indicator = document.getElementById('sync-indicator');     if (!silent) indicator.style.display = 'flex';      try {         // Fetch baseli...` |
| 277 | ProceduralSegment | `Segment_L277` | `f6458bb4-a9d5-1ea7-0c73-0ee8bd7fb12b` | 1148 | `iframe.contentWindow.syncIntelligence(advCurrentMonth, advCurrentYear);         }     } catch (err) {         console.error('❌ Data Sync Failed:',...` |
| 304 | ProceduralSegment | `Segment_L304` | `d8b6133b-322c-fb7a-82da-33ce9770dbe1` | 1115 | `}         sel.addEventListener('change', () => {             advCurrentYear = parseInt(sel.value);             // Sync other year selects...` |
| 331 | ProceduralSegment | `Segment_L331` | `bb9b155c-695f-936b-3044-78a9da962445` | 1176 | `document.getElementById('main-tabs').addEventListener('click', (e) => {         if (e.target.classList.contains('tab')) { switchTab(e.target.dataset....` |
| 358 | ProceduralSegment | `Segment_L358` | `4e3284f6-5fc1-2457-151e-a6995abecfaa` | 1132 | `if (btnAssign) {              assignCase(btnAssign.dataset.caseId);          } else if (btnFiles) {              const c = window.allCases.find(x =...` |
| 381 | ProceduralSegment | `Segment_L381` | `8ee5871b-f713-04d7-a8b5-637a215c3832` | 1125 | `openChat(btnChat.dataset.caseId, 'designer');         }     });      document.getElementById('users-tbody').addEventListener('click', (e) => {...` |
| 404 | ProceduralSegment | `Segment_L404` | `6b81f6ab-dbc4-4f8d-3ad7-1402344bf915` | 1115 | `}     });      document.getElementById('all-cases-tbody').addEventListener('click', (e) => {         const btnFiles = e.target.closest('.btn-open-...` |
| 423 | ProceduralSegment | `Segment_L423` | `dd425ce6-c641-77e4-6752-5129f2f5a16c` | 1126 | `window.open(`https://wa.me/?text=${text}`, '_blank');         } else if (btnPaid) {             const caseId = btnPaid.dataset.caseId;...` |
| 445 | ProceduralSegment | `Segment_L445` | `d29524c8-0ef5-a1ef-d00b-2b56bf0a3ded` | 1152 | `document.getElementById('btn-send-chat').addEventListener('click', sendChatMessage);     document.getElementById('chat-input').addEventListener('keyp...` |
| 462 | ProceduralSegment | `Segment_L462` | `c83ee5db-31c3-8013-75c9-ba415988659f` | 1158 | `document.getElementById('tab-clinical').style.color = 'var(--text-muted)';         loadMessages();     });      document.getElementById('search-ad...` |
| 489 | ProceduralSegment | `Segment_L489` | `546160bb-ff90-711a-535a-687f3e775349` | 1369 | `document.getElementById('chat-case-label').innerText = `Case #${caseId} · ${participant}`;     document.getElementById('chat-drawer').style.right = '...` |
| 513 | ProceduralSegment | `Segment_L513` | `90fbdc77-5d08-54f4-7636-fafff075315a` | 1180 | `<div style="font-size: 0.6rem; color: var(--text-muted); margin-bottom: 0.2rem; font-weight: 700;">${m.role.toUpperCase()}</div>             <div sty...` |
| 543 | ProceduralSegment | `Segment_L543` | `7d3487fb-7800-ea7f-050c-3f08335d813d` | 1140 | `document.getElementById('panel-' + name).classList.add('active');     btn.classList.add('active');          // If switching to analytics, trigger a...` |
| 569 | ProceduralSegment | `Segment_L569` | `e495086c-eda6-c3d0-bf9f-352348ed1231` | 1201 | `const indicator = document.getElementById('sync-indicator');     if (!silent) indicator.style.display = 'flex';      try {         designers = awa...` |
| 593 | ProceduralSegment | `Segment_L593` | `84a9cc38-34d8-1b84-7554-dda5b2cb34c5` | 1973 | `} finally {         if (!silent) setTimeout(() => { indicator.style.display = 'none'; }, 2000);     } }  async function loadPendingCases(query =...` |
| 606 | ProceduralSegment | `Segment_L606` | `37c07f7f-894a-c110-c203-35a115d20d89` | 1576 | `const qtbody = document.getElementById('qc-tbody');     qtbody.innerHTML = qc.length ? qc.map(c => `<tr><td><strong>#${c.id}</strong></td><td>${c.den...` |
| 608 | ProceduralSegment | `Segment_L608` | `3ac06aa9-7841-95be-2f76-217ab0aba543` | 1326 | `}  async function loadAllCases(query = '') {     const res = await fetch(`/admin/cases${query}`, { headers: Auth.getHeaders() });     if (!res.ok)...` |
| 624 | ProceduralSegment | `Segment_L624` | `160df092-90f0-2d47-e9ae-0f0192189be7` | 1169 | `}         }         const priceInput = `<input type="number" step="0.01" class="input-price" data-case-id="${c.id}" value="${c.price || 0}" style="w...` |
| 636 | ProceduralSegment | `Segment_L636` | `7b6059d3-8900-6543-08bb-938142372bcf` | 1166 | `const protectedEmails = ['bahram.sediqi@gmail.com', 'admin@123.com'];          tbody.innerHTML = users.map(u => {         const isProtected = prote...` |
| 652 | ProceduralSegment | `Segment_L652` | `9f45ab4f-f5c4-cbc6-26e8-70fc978e7d95` | 1137 | `const requests = await res.json();     const tbody = document.getElementById('requests-tbody');     tbody.innerHTML = requests.length ? requests.map...` |
| 665 | ProceduralSegment | `Segment_L665` | `459479bb-c073-c00b-dba4-fc6ae7afbb27` | 1149 | `} `; document.head.appendChild(pulseStyle);  async function createUser() {     const email = document.getElementById('new-email').value;     con...` |
| 687 | ProceduralSegment | `Segment_L687` | `ca8d6a8c-4800-0b1c-c350-c8fd52f09211` | 1173 | `const dpEl = document.getElementById(`dp-${caseId}`);     const designerPrice = dpEl ? parseFloat(dpEl.value || 0) : 0;      if (!designerId) retur...` |
| 716 | ProceduralSegment | `Segment_L716` | `077e5eca-e67f-c287-97f5-ce792ff32d45` | 1148 | `}  /**  * 🎨 Global Modal Controller  */ window.showConfirm = function(options) {     const overlay = document.getElementById('modal-overlay');...` |
| 740 | ProceduralSegment | `Segment_L740` | `c0f2c931-a5bc-874c-a19f-e69401cd9084` | 1123 | `setTimeout(() => { overlay.style.display = 'none'; resolve(true); }, 200);             cleanup();         };         const cleanup = () => {...` |
| 761 | ProceduralSegment | `Segment_L761` | `b8f7e9cb-fce3-1fc0-1393-b4cf1a492a41` | 1238 | `console.error('Failed to load advanced registry:', err);     } }  function renderAdvancedTable(cases) {     const tbody = document.getElementById...` |
| 784 | ProceduralSegment | `Segment_L784` | `8d9a370d-42c2-7dfd-7328-77ce7a73c65f` | 1138 | `</select>             </td>             <td style="color:var(--text-muted); font-size:0.65rem;">${new Date(c.created_at).toLocaleDateString()}</td>...` |
| 802 | ProceduralSegment | `Segment_L802` | `a9c3b628-5e62-26f0-0911-9fe40fc18222` | 1177 | `const saveBtn = e.target.closest('.btn-save-adv');     const deleteBtn = e.target.closest('.btn-delete-adv');          if (saveBtn) handleAdvancedA...` |
| 831 | ProceduralSegment | `Segment_L831` | `670a43d9-8806-fa15-b342-6da5e3392e60` | 1152 | `const designer_id = document.getElementById(`adv-designer-${caseId}`).value;     const price = document.getElementById(`adv-price-${caseId}`).value;...` |
| 854 | ProceduralSegment | `Segment_L854` | `f0c6c2b0-a16a-f8ee-bb00-0a785e4556f0` | 882 | `btn.disabled = false;         btn.innerText = 'Save';     } }  async function deleteCase(caseId) {     const btn = document.querySelector(`.btn-...` |

### File: `server\features\design-studio\routes.js` <a name="serverfeaturesdesign-studioroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `a6cca223-8f51-8cd6-25a9-0a6384534142` | 821 | `const express = require('express'); const router = express.Router(); const path = require('path'); const authMiddleware = require('../auth/auth.mid...` |

### File: `server\features\design-studio\ui\index.html` <a name="serverfeaturesdesign-studiouiindexhtml"></a>

Total chunks: **22**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `d3682b62-c3be-ddc3-72e1-79e3fc97e055` | 1174 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 20 | ProceduralSegment | `Segment_L20` | `ccc20742-f0e1-68f1-2611-b856909ad95b` | 1135 | `.case-card {              background: var(--glass-bg);              border: 1px solid var(--glass-border);              border-radius: 1.25rem;...` |
| 50 | ProceduralSegment | `Segment_L50` | `2461829d-026a-a7bb-c32b-f7b1198778bd` | 1390 | `font-weight: 800;             margin-top: 1rem;             width: 100%;             transition: all 0.3s;         }         .btn-upload:hover {...` |
| 70 | ProceduralSegment | `Segment_L70` | `d65e47f9-eeb4-81f5-018c-d8e0434920cd` | 1152 | `</div>         </header>          <div class="medical-glass" style="padding: 2rem;">             <h2 style="font-size: 1.3rem; margin-bottom: 2rem...` |
| 85 | ProceduralSegment | `Segment_L85` | `9307c1e1-8088-8275-9e86-7dd367f24fd1` | 1296 | `<h2 style="margin: 0; font-size: 1.1rem; color: var(--primary);" data-i18n="chat_title">Case Thread</h2>             <button id="btn-close-chat" styl...` |
| 101 | ProceduralSegment | `Segment_L101` | `a319b68f-94d4-e76a-500b-9418595f02e4` | 1275 | `<div class="medical-glass" style="width: 100%; max-width: 500px; padding: 2.5rem; border-color: var(--success);">             <h2 style="margin: 0 0...` |
| 110 | ProceduralSegment | `Segment_L110` | `14bef1ec-fdd1-67ed-64cd-1adc88a01667` | 1190 | `<div id="draft-file-list" style="margin-top: 0.5rem; display: flex; flex-direction: column; gap: 0.3rem;"></div>                 </div>...` |
| 121 | ProceduralSegment | `Segment_L121` | `b484cdbe-6a04-dd30-0aaf-0812a04279d8` | 1158 | `</div>             </div>         </div>     </div>      <script>         const user = Auth.getUser();          document.addEventListener('DOM...` |
| 149 | ProceduralSegment | `Segment_L149` | `6617ca70-19c2-f94e-8e69-566944868b90` | 1118 | `await transitionCase(caseId, 'In Progress');                 } else if (target.classList.contains('btn-upload-draft')) {                     uploadD...` |
| 164 | ProceduralSegment | `Segment_L164` | `66018604-03cc-cb9d-b96e-4421179b95f5` | 1167 | `});          async function fetchAssignments() {             try {                 const res = await fetch(`/api/cases?role=designer&user_id=${use...` |
| 183 | ProceduralSegment | `Segment_L183` | `7af1f60d-cbf9-d56c-5622-3ceabb98e610` | 1330 | `return `                     <div class="case-card">                         <div style="display: flex; justify-content: space-between; align-items:...` |
| 195 | ProceduralSegment | `Segment_L195` | `b980ef6f-9837-128b-a5ab-daf7f920b2b8` | 1229 | `${c.status === 'Assigned' ? `                                 <button class="btn btn-upload btn-start" data-case-id="${c.id}">${window.i18n.t('ds_sta...` |
| 204 | ProceduralSegment | `Segment_L204` | `67f3b330-35bb-52e2-93a6-8b69451c9bd1` | 1124 | `</div>                     </div>                 `}).join('');             } catch (err) { console.error(err); }         }          async funct...` |
| 229 | ProceduralSegment | `Segment_L229` | `5c78977c-b61b-e347-7dd0-f6f7d25af153` | 1142 | `let activeDraftCaseId = null;                  const draftFileInput = document.getElementById('draft-file-input');         const btnAddDraftFiles =...` |
| 254 | ProceduralSegment | `Segment_L254` | `9bda42bf-2910-b39d-4b86-6a7ae963fdb4` | 1118 | `selectedDraftFiles.forEach((f, idx) => {                 const item = document.createElement('div');                 item.style = 'display: flex; ju...` |
| 268 | ProceduralSegment | `Segment_L268` | `77485b43-f555-254d-b624-e58ecb7e089e` | 1125 | `selectedDraftFiles.splice(idx, 1);                                  draftFileList.innerHTML = '';                 selectedDraftFiles.forEach((f, in...` |
| 283 | ProceduralSegment | `Segment_L283` | `e24fc62b-7af0-5bbb-124a-14295d0add02` | 1121 | `document.getElementById('draft-case-id-display').textContent = `#${caseId}`;             selectedDraftFiles = [];             draftFileList.innerHTM...` |
| 301 | ProceduralSegment | `Segment_L301` | `7d27c3d2-3a4c-a292-1cb8-67f1c0a75cdc` | 1137 | `try {                 statusText.innerText = "Authorizing Upload...";                 progress.style.width = "20%";...` |
| 325 | ProceduralSegment | `Segment_L325` | `d60c1e97-3a52-c5df-7f6b-e37cf63998dd` | 1115 | `const { fileNames } = await uploadRes.json();                                          statusText.innerText = "Saving Draft Paths...";...` |
| 343 | ProceduralSegment | `Segment_L343` | `943ac701-ed6c-651b-767a-e6d668106894` | 1313 | `throw new Error('Database save failed');                     }                 }             } catch (err) {                  UI.showNotification(...` |
| 364 | ProceduralSegment | `Segment_L364` | `19d1ded7-30c6-6015-f024-8d8962cf6a61` | 1141 | `<div style="font-size: 0.65rem; color: var(--text-muted); margin-bottom: 0.4rem; font-weight: 700;">${m.role.toUpperCase()}</div>...` |
| 387 | ProceduralSegment | `Segment_L387` | `fa946aaf-909d-4438-f34b-951a577eabc9` | 155 | `}     </script> </body> </html>` |

### File: `server\features\landing\routes.js` <a name="serverfeatureslandingroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `bcd62168-e61b-9feb-cb53-4b4a8766e684` | 348 | `const express = require('express'); const router = express.Router(); const path = require('path');  // 🚪 Gateway Entry router.get('/', (req, res)...` |

### File: `server\features\landing\ui\index.html` <a name="serverfeatureslandinguiindexhtml"></a>

Total chunks: **11**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `f539b594-78af-399d-5c54-4d60cc2fb0f9` | 1147 | `<!DOCTYPE html> <html lang="en">  <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 28 | ProceduralSegment | `Segment_L28` | `fd1885a1-927a-d0a7-5b8f-6a88feb831aa` | 1129 | `.theme-btn {             position: fixed;             top: 1.5rem;             right: 1.5rem;             width: 48px;             height: 48px;...` |
| 62 | ProceduralSegment | `Segment_L62` | `2ea7904d-e34e-857e-09d1-d48a6f2f9652` | 1102 | `}          .gateway-header {             margin-bottom: 4rem;         }          .gateway-cards {             display: flex;             gap:...` |
| 97 | ProceduralSegment | `Segment_L97` | `7cf7acdd-2339-a7c8-5312-d0d1c273c7be` | 1129 | `[data-theme='dark'] .portal-card:hover {             box-shadow: 0 20px 50px rgba(99, 102, 241, 0.2);         }          .portal-icon {...` |
| 136 | ProceduralSegment | `Segment_L136` | `d2ac36a4-a054-e8bf-d55a-a0cb206335a3` | 1175 | `}     </style> </head>  <body>      <!-- ☀️🌙 Floating Theme Toggle -->     <div class="theme-btn" title="Toggle Dark/Light Mode">         <spa...` |
| 161 | ProceduralSegment | `Segment_L161` | `58c59b13-0978-eceb-34c4-0950e31a5e0c` | 1175 | `<p class="portal-desc" data-i18n="gw_admin_desc">Full system control: Manage users, assign cases, and                     perform Quality Assurance r...` |
| 178 | ProceduralSegment | `Segment_L178` | `49dde15f-d566-5d46-3f71-f5a919af5a45` | 1115 | `payment history.</p>             </a>              <!-- Designer Card -->             <a href="/designer" class="portal-card" id="card-designer" s...` |
| 196 | ProceduralSegment | `Segment_L196` | `58725bf5-636e-6e30-bf77-5422f0e75573` | 1118 | `<!-- Settings Card (NEW) -->             <a href="/settings" class="portal-card" id="card-settings" style="display:none;">                 <span cla...` |
| 221 | ProceduralSegment | `Segment_L221` | `4b0e269b-6d82-e64b-e1e1-0caa3caef8c1` | 1157 | `document.getElementById('user-email').innerText = user.email;              // 🛡️ Role-based portal visibility             if (user.role === 'admin'...` |
| 241 | ProceduralSegment | `Segment_L241` | `77595a39-85c2-6934-6de4-fe23c3104601` | 1175 | `const aDesc = document.getElementById('analytics-desc');              if (user.role === 'admin') {                 aTitle.setAttribute('data-i18n',...` |
| 261 | ProceduralSegment | `Segment_L261` | `a65e009f-bed7-138c-7a0b-41b3554d6df2` | 245 | `Auth.logout();                 window.location.href = '/';             });         });     </script> </body>  </html>` |

### File: `server\features\public-gateway\public\about.html` <a name="serverfeaturespublic-gatewaypublicabouthtml"></a>

Total chunks: **11**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `54659e19-d631-4912-02a2-5a6a33592647` | 1132 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 21 | ProceduralSegment | `Segment_L21` | `dfd51bb3-f1c3-6e14-2b75-4d3068c6025a` | 1350 | `<div class="logo-text">CAD DENTAL STUDIO</div>             <div class="tagline">caddentalstudio.services</div>         </div>         <nav>...` |
| 39 | ProceduralSegment | `Segment_L39` | `543eff39-dae5-9f49-789e-270146706d7d` | 1123 | `<option value="en">EN</option>                         <option value="tr">TR</option>                     </select>                 </li>...` |
| 60 | ProceduralSegment | `Segment_L60` | `1255939e-f04e-1f52-6b3f-6cd9d65b2cf3` | 1223 | `By combining aesthetics, function, and manufacturability, we help clinics achieve faster,             more predictable, and more reliable restorative...` |
| 80 | ProceduralSegment | `Segment_L80` | `8d2ae8ec-f590-5090-64f0-eb3d030ed58e` | 1177 | `<ul class="about-list">                 <li data-i18n="about_team_li1">A <strong>Senior Digital Architect</strong> experienced in complex CAD/CAM res...` |
| 96 | ProceduralSegment | `Segment_L96` | `cb5f22b8-cca7-5f09-ffde-382e4c49eb44` | 1126 | `<div class="about-feature-grid">                  <div class="about-feature-card">                     <div class="about-feature-card-icon">🔒</div>...` |
| 114 | ProceduralSegment | `Segment_L114` | `47494314-6089-95b2-cdf4-a7577335d02b` | 1237 | `<li data-i18n="about_feature_cloud_li2">Regionalized data protection</li>                         <li data-i18n="about_feature_cloud_li3">HIPAA/GDPR-...` |
| 136 | ProceduralSegment | `Segment_L136` | `3396a9d9-3f6f-87c8-ed28-82dddf613c2a` | 1132 | `<h2 data-i18n="about_philo_title">Our Philosophy</h2>             <p data-i18n="about_philo_p1">                 We do not see ourselves as an outso...` |
| 155 | ProceduralSegment | `Segment_L155` | `c8155878-235c-a7d8-e3fd-84e820ed0e2c` | 1211 | `<!-- ── Section 4: Why Turkey? ─────────────────────────────────────── -->         <div class="about-section">             <div class="about-section...` |
| 171 | ProceduralSegment | `Segment_L171` | `5f1b0a29-1af4-eef8-8c08-ba390e706ae1` | 1241 | `<p style="margin-top: 1.2rem;" data-i18n="about_turkey_p3">                 We combine global-quality digital design with efficient communication...` |
| 192 | ProceduralSegment | `Segment_L192` | `c3680f09-ea2e-b636-54bb-07fe5bf0a5d1` | 409 | `if (langSelect) {                 langSelect.value = window.i18n.lang;                 langSelect.addEventListener('change', (e) => {...` |

### File: `server\features\public-gateway\public\contact.html` <a name="serverfeaturespublic-gatewaypubliccontacthtml"></a>

Total chunks: **7**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `3e508b53-5e77-4a94-3164-0fea7fbc0976` | 1121 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 21 | ProceduralSegment | `Segment_L21` | `dcc092b0-3eea-75bf-ad23-ea93018969f8` | 1133 | `</div>         <nav>             <ul>                 <li><a href="/#section-0">Home</a></li>                 <li><a href="/#section-1">Products</...` |
| 42 | ProceduralSegment | `Segment_L42` | `933ceae6-de9b-858e-9483-56fd97c15850` | 1200 | `<div style="max-width: 960px; margin: 0 auto;">              <!-- Page heading — same typography as section headings -->             <div style="te...` |
| 53 | ProceduralSegment | `Segment_L53` | `e5aa44cf-92b1-6c44-db29-3eeda29f55a6` | 1139 | `<!-- Email -->                 <a href="mailto:support@caddentalstudio.services" class="contact-card">                     <div class="contact-card-...` |
| 66 | ProceduralSegment | `Segment_L66` | `658b5116-4b1a-1ed1-4aa5-2b8b0a03f538` | 1160 | `<div class="contact-card-label" style="color: #25D366;">DIRECT LINE & WHATSAPP</div>                     <div class="contact-card-value">+90 552 447...` |
| 78 | ProceduralSegment | `Segment_L78` | `f33b68d0-3e33-deca-70b0-c18c43d01a37` | 1416 | `<span class="contact-card-btn contact-card-btn-ig">View Portfolio →</span>                 </a>              </div>              <!-- Trust note...` |
| 91 | ProceduralSegment | `Segment_L91` | `b24e1025-2ef8-e4da-15dc-1e2c4e35c405` | 186 | `</div>          </div>     </div>  </body> </html>` |

### File: `server\features\public-gateway\public\index.html` <a name="serverfeaturespublic-gatewaypublicindexhtml"></a>

Total chunks: **4**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `5edc083e-50de-e5a7-222b-6e09e539401a` | 1137 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 22 | ProceduralSegment | `Segment_L22` | `66c9cb9d-00b4-5c9e-750b-6dfa29f723a7` | 1223 | `<div class="tagline">caddentalstudio.services</div>         </div>         <nav>             <ul>                 <li><a href="#section-hero" data...` |
| 37 | ProceduralSegment | `Segment_L37` | `232f547a-4ebe-6de7-1c17-868fbb7b43bc` | 2147 | `<option value="en">EN</option>                         <option value="tr">TR</option>                     </select>                 </li>...` |
| 60 | ProceduralSegment | `Segment_L60` | `832e2ea9-f7d5-a5fc-a389-198321dcca11` | 158 | `</svg>     </a> </body> </html>` |

### File: `server\features\public-gateway\public\main.js` <a name="serverfeaturespublic-gatewaypublicmainjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 57 | Class | `LandingManager` | `b0aab474-a210-4a75-ba87-6086eeaac8a7` | 31153 | `class LandingManager {     constructor() {         this.container = document.getElementById('scroll-container');         this.dotsContainer = docum...` |

### File: `server\features\public-gateway\public\model-viewer.min.js` <a name="serverfeaturespublic-gatewaypublicmodel-viewerminjs"></a>

Total chunks: **44**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 6 | Function | `t` | `d182c88e-6d29-a6fe-0b7b-6631cb94b977` | 703 | `const t=(t,e)=>"method"===e.kind&&e.descriptor&&!("value"in e.descriptor)?{...e,finisher(i){i.createProperty(e.key,t)}}:{kind:"field",key:Symbol(),pla...` |
| 22 | Function | `Fc` | `a4432cc9-5d24-746b-73b3-ed89722f5976` | 867 | `*/;const Fc=window,Qc=Fc.ShadowRoot&&(void 0===Fc.ShadyCSS||Fc.ShadyCSS.nativeShadow)&&"adoptedStyleSheets"in Document.prototype&&"replace"in CSSStyle...` |
| 27 | Function | `zc` | `bb255955-7222-7220-da7c-1f721ede79f8` | 5824 | `*/;var zc;const Vc=window,Wc=Vc.trustedTypes,qc=Wc?Wc.emptyScript:"",Xc=Vc.reactiveElementPolyfillSupport,jc={toAttribute(t,e){switch(e){case Boolean:...` |
| 33 | Function | `Zc` | `dfa81f24-477e-23a9-cc49-afe0bcbb83bc` | 9192 | `var Zc;$c[Jc]=!0,$c.elementProperties=new Map,$c.elementStyles=[],$c.shadowRootOptions={mode:"open"},null==Xc||Xc({ReactiveElement:$c}),(null!==(zc=Vc...` |
| 43 | Function | `Vh` | `326407e0-3f53-26db-3fae-c9b8634e8cd3` | 5824 | `*/;var Vh;const Wh=window,qh=Wh.trustedTypes,Xh=qh?qh.emptyScript:"",jh=Wh.reactiveElementPolyfillSupport,Yh={toAttribute(t,e){switch(e){case Boolean:...` |
| 49 | Block | `tu` | `50ed273a-d0e8-8b47-9cec-1ca3aac23469` | 1323 | `var tu,eu;Zh[$h]=!0,Zh.elementProperties=new Map,Zh.elementStyles=[],Zh.shadowRootOptions={mode:"open"},null==jh||jh({ReactiveElement:Zh}),(null!==(Vh...` |
| 64 | Function | `ru` | `f2ea999e-605d-119a-045a-c6453c894703` | 3700 | `const ru=null!=navigator.xr&&null!=self.XRSession&&null!=navigator.xr.isSessionSupported,su=ru&&null!=self.XRSession.prototype.requestHitTestSource,au...` |
| 79 | Block | `xu` | `5ecb51e3-56e6-5852-0c9d-6afb6725646e` | 472 | `var xu=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(s<...` |
| 542 | Block | `cA` | `74de5df0-109a-ad2d-3885-653438ec04a3` | 953 | `*/var cA,hA;const uA=Symbol("retainerCount"),dA=Symbol("recentlyUsed"),AA=Symbol("evict"),pA=Symbol("evictionThreshold"),mA=Symbol("cache");class gA{c...` |
| 556 | Function | `fA` | `78a53789-e7fd-73f1-c70b-9409ee4cbb2e` | 954 | `*/const fA=t=>{const e=new Map;for(const i of t.mappings)for(const t of i.variants)e.set(t,{material:null,gltfMaterialIndex:i.material});return e};cla...` |
| 570 | Function | `_A` | `ff4eaee7-811c-e2cf-a024-fc0e81eb374d` | 42918 | `*/var _A,yA;ei.DEFAULT_ANISOTROPY=4;const EA=new Map,xA=new Map;let SA;const CA=new class extends Kl{constructor(t){super(t),this.decoderPath="",this....` |
| 585 | Function | `Gp` | `52473530-c4ee-120f-31b5-b3924688c9ef` | 4087 | `const Gp=t=>void 0!==t.material&&t.userData&&t.userData.variantMaterials&&!!Array.from(t.userData.variantMaterials.values()).filter((t=>Hp(t.material)...` |
| 599 | Class | `qp` | `ab2fcace-b070-8cc4-0c0e-45ab1ec291ca` | 631 | `*/class qp{constructor(t=50){this.velocity=0,this.naturalFrequency=0,this.setDecayTime(t)}setDecayTime(t){this.naturalFrequency=1/Math.max(.001,t)}upd...` |
| 613 | Function | `Xp` | `0ed0c4aa-f4ce-dc1b-ce9b-f4acd4338d77` | 2426 | `*/const Xp=.2,jp=Math.PI/24,Yp=new Ue,Kp=(t,e,i)=>{let n=e>0?i>0?0:-Math.PI/2:i>0?Math.PI/2:Math.PI;for(let r=0;r<=12;++r)t.push(e+.17*Math.cos(n),i+....` |
| 627 | Function | `t` | `0678da45-fe1d-2aa1-0ffb-7c9995f6da23` | 2975 | `*/const $p=(t,e)=>({type:"number",number:t,unit:e}),Zp=(()=>{const t={};return e=>{const i=e;if(i in t)return t[i];const n=[];let r=0;for(;e;){if(++r>...` |
| 656 | Function | `um` | `42b6561b-8a66-5e87-f51d-76a9327e3b53` | 3478 | `var um,dm,Am;const pm=Symbol("evaluate"),mm=Symbol("lastValue");class gm{constructor(){this[um]=null}static evaluatableFor(t,e=om){if(t instanceof gm)...` |
| 670 | Function | `Dm` | `3819b22f-6fed-06b8-7dc0-eea7cd0950e8` | 1356 | `*/var Dm,Lm,Um,Pm;const Nm=Symbol("instances"),Fm=Symbol("activateListener"),Qm=Symbol("deactivateListener"),Om=Symbol("notifyInstances"),km=Symbol("n...` |
| 685 | Function | `jm` | `283896d4-47d7-1c02-19ae-84e119bc6b1b` | 1444 | `const jm=t=>{const e=t.observeEffects||!1,i=t.intrinsics instanceof Function?t.intrinsics:()=>t.intrinsics;return(n,r)=>{const s=n.updated,a=n.connect...` |
| 714 | Function | `r` | `0f18ec45-c02f-5cc6-b12f-e46926c395fb` | 14837 | `var $m=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(s<...` |
| 728 | Function | `tf` | `cec7bb37-13e9-3340-e06f-9a1ef74745af` | 17848 | `*/const tf=150,ef="not-presenting",nf="session-started",rf="object-placed",sf="failed",af="tracking",of="not-tracking",lf=new li,cf=new oi,hf=new Qi,u...` |
| 742 | Function | `vf` | `34534cf0-bf22-e9ba-fe0f-867e41c6baf5` | 3421 | `*/const vf=Symbol("prepared"),_f=Symbol("prepare"),yf=Symbol("preparedGLTF"),Ef=Symbol("clone");class xf{constructor(t){this[yf]=t}static prepare(t){i...` |
| 756 | Function | `Lf` | `13ebe290-469b-d318-27af-951f4b52a944` | 19634 | `*/const Lf=Symbol("correlatedSceneGraph");class Uf extends xf{static[_f](t){const e=super[_f](t);null==e[Lf]&&(e[Lf]=Df.from(e));const{scene:i}=e,n=ne...` |
| 770 | Block | `jf` | `17bb86cf-8cd2-603d-8d5c-88616d2be4a3` | 2725 | `*/const jf={topLight:{intensity:500,position:[.418,16.199,.3]},room:{position:[-.757,13.219,.717],scale:[31.713,28.305,28.591]},boxes:[{position:[-10....` |
| 784 | Function | `Jf` | `ccf79a6b-b7a0-ee99-2c3a-4fea0219fe5b` | 6404 | `*/const Jf=20,$f=/\.hdr(\.js)?$/;class Zf{constructor(t){this.threeRenderer=t,this.lottieLoaderUrl="",this._ldrLoader=null,this._imageLoader=null,this...` |
| 798 | Function | `tv` | `439c81c4-588d-3e6d-6a6f-dca6a2ff4517` | 7368 | `*/const tv=[1,.79,.62,.5,.4,.31,.25],ev="high-performance";class iv extends xe{constructor(t){super(),this.loader=new DA(Uf),this.width=0,this.height=...` |
| 812 | Block | `nv` | `89033af6-f734-3913-4928-2816c21dff88` | 215 | `*/const nv=Symbol("correlatedObjects"),rv=Symbol("onUpdate");class sv{constructor(t,e){this[rv]=t,this[nv]=e}}` |
| 826 | Function | `av` | `60945f95-913c-6d38-58de-e4a7c855ef3e` | 2056 | `*/const av=new Pn,ov=new Nr(2,2);let lv=0;const cv=Symbol("threeTexture"),hv=Symbol("threeTextures");class uv extends sv{get[cv](){var t;return null==...` |
| 841 | Function | `pv` | `f3d7228c-7a71-8907-324a-808df6cf4bb5` | 1966 | `const pv=new Map([[Av.Repeat,O],[Av.ClampToEdge,k],[Av.MirroredRepeat,G]]),mv=new Map([[O,Av.Repeat],[k,Av.ClampToEdge],[G,Av.MirroredRepeat]]),gv=new...` |
| 855 | Block | `Mv` | `74989e9f-637d-e84a-5043-995ec9dc0ec9` | 512 | `*/const Mv=Symbol("image"),bv=Symbol("sampler"),Tv=Symbol("threeTexture");class Bv extends sv{constructor(t,e){super(t,new Set(e?[e]:[])),this[bv]=new...` |
| 869 | Function | `Rv` | `e45e0294-fa90-81b3-0f8a-f209bf9287e1` | 2855 | `*/var Rv,Dv,Lv;const Uv=Symbol("texture"),Pv=Symbol("transform"),Nv=Symbol("materials"),Fv=Symbol("usage"),Qv=Symbol("onUpdate"),Ov=Symbol("activeVide...` |
| 884 | Block | `Hv` | `e044b8b8-f655-896c-123a-b158f6e2d27b` | 1144 | `const Hv=Symbol("threeMaterial"),zv=Symbol("threeMaterials"),Vv=Symbol("baseColorTexture"),Wv=Symbol("metallicRoughnessTexture");class qv extends sv{c...` |
| 898 | Function | `Xv` | `23979c58-b480-6a28-9d5f-6e3b35129b36` | 10726 | `*/var Xv,jv;const Yv=Symbol("pbrMetallicRoughness"),Kv=Symbol("normalTexture"),Jv=Symbol("occlusionTexture"),$v=Symbol("emissiveTexture"),Zv=Symbol("b...` |
| 912 | Function | `g_` | `ed54a748-bb1d-aacd-ce40-bc92528076bd` | 3811 | `*/var g_,f_,v_,__,y_,E_;const x_=Symbol("materials"),S_=Symbol("hierarchy"),C_=Symbol("roots"),I_=Symbol("primitives"),w_=Symbol("prepareVariantsForEx...` |
| 926 | Block | `F_` | `bffe8c3a-a469-4725-2070-aac2561b2c0f` | 473 | `*/var F_=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(...` |
| 941 | Class | `z_` | `c4bfe4ed-bde3-faaf-457c-09d3200f18ff` | 5867 | `class z_ extends hr{constructor(){super(void 0,new Pn({depthWrite:!1})),this.height=0,this.radius=0,this.resolution=0,this.userData.noHit=!0}get map()...` |
| 969 | Class | `ty` | `b4b1ec61-e36f-4697-1876-c2e46a6af896` | 4087 | `*/class ty extends dn{constructor(t,e,i){super(),this.camera=new Yr,this.renderTarget=null,this.renderTargetBlur=null,this.depthMaterial=new ao,this.h...` |
| 983 | Function | `ey` | `75ec9ffb-7eda-a906-6386-1fdb0b894763` | 14711 | `*/const ey=new li,iy=new li,ny=new li,ry=new class{constructor(t,e,i=0,n=1/0){this.ray=new Fi(t,e),this.near=i,this.far=n,this.camera=null,this.layers...` |
| 997 | Class | `ly` | `4006bec8-22af-f9bb-65f1-8b239fde12c3` | 1008 | `*/class ly extends EventTarget{constructor(){super(...arguments),this.ongoingActivities=new Set,this.totalProgress=0}get ongoingActivityCount(){return...` |
| 1011 | Function | `cy` | `9477f0fa-ed07-93f2-8a5a-22b4b9a45b0a` | 7331 | `*/var cy,hy,uy,dy,Ay,py,my,gy,fy,vy,_y,yy,Ey,xy=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i)...` |
| 1026 | Block | `aE` | `84d19196-5d41-bc24-4a84-9e7a98ddc3d3` | 559 | `var aE=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(s<...` |
| 1033 | Function | `gE` | `9679033f-343a-7317-1337-9644df55c60d` | 20733 | `var gE=Uint8Array,fE=Uint16Array,vE=Int32Array,_E=new gE([0,0,0,0,0,0,0,0,1,1,1,1,2,2,2,2,3,3,3,3,4,4,4,4,5,5,5,5,0,0,0,0]),yE=new gE([0,0,0,0,1,1,2,2...` |
| 1062 | Function | `_x` | `0ced8f05-e506-4ba6-e47a-64df4fe456fd` | 1081 | `var _x=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(s<...` |
| 1077 | Block | `Vx` | `ded4add1-e0da-7411-c779-60ea37a4349d` | 656 | `var Vx=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(s<...` |
| 1092 | Function | `nS` | `90c8a222-4de4-95d7-6022-9d182ddbe526` | 32224 | `var nS=function(t,e,i,n){for(var r,s=arguments.length,a=s<3?e:null===n?n=Object.getOwnPropertyDescriptor(e,i):n,o=t.length-1;o>=0;o--)(r=t[o])&&(a=(s<...` |

### File: `server\features\public-gateway\public\style.css` <a name="serverfeaturespublic-gatewaypublicstylecss"></a>

Total chunks: **20**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `1015f653-c8dd-c6db-9054-19cd3d6c680e` | 1134 | `/**  * 🦷 CAD Dental Studio - Public Gateway Style  * Dual-Pane High-Utility Design  */  :root {     --primary: #0047ab;     --primary-dark: #00...` |
| 47 | ProceduralSegment | `Segment_L47` | `9c990104-8ebe-78cb-0399-4bd6aa0ae9c4` | 1129 | `background: var(--bg-light);     overflow-x: hidden; }  header {     position: fixed;     top: 0; width: 100%;     padding: 1rem 5%;     displ...` |
| 76 | ProceduralSegment | `Segment_L76` | `f82e6026-39c5-58eb-66b7-81200ac1da75` | 1112 | `.btn-login-nav {     background: var(--primary);     color: white !important;     padding: 0.6rem 1.5rem;     border-radius: 2rem;     box-shadow...` |
| 120 | ProceduralSegment | `Segment_L120` | `a566e16f-8626-50aa-5cf8-2f7691876919` | 1142 | `input, select {     outline: none;     transition: border-color 0.3s, box-shadow 0.3s; }  input:focus, select:focus {     border-color: var(--pr...` |
| 170 | ProceduralSegment | `Segment_L170` | `e06eeb1b-33b7-bc0d-27aa-f1c8280fab33` | 1121 | `}  /* 🎥 Cinematic Hero Section */ .hero-section {     position: relative;     height: 100vh;     width: 100%;     overflow: hidden;     backgr...` |
| 215 | ProceduralSegment | `Segment_L215` | `1551adbb-671a-6daf-30de-6a9c3733790a` | 1144 | `justify-content: center;     padding: 0 10%;     max-width: 800px; }  .hero-title {     font-family: 'Outfit', sans-serif;     font-size: 5rem;...` |
| 259 | ProceduralSegment | `Segment_L259` | `a02de58b-47d8-13a5-2094-3e0c0de46ef5` | 1320 | `}  .whatsapp-widget:hover {     transform: scale(1.1); }  @keyframes pulse-wa {     0% { box-shadow: 0 0 0 0 rgba(37, 211, 102, 0.7); }     70...` |
| 302 | ProceduralSegment | `Segment_L302` | `08ee1ef5-1fdf-c0f9-c886-12a9439856bb` | 1139 | `}  .contact-grid {     max-width: 1000px;     margin: -3.5rem auto 4rem;     padding: 0 2rem;     display: grid;     grid-template-columns: rep...` |
| 345 | ProceduralSegment | `Segment_L345` | `84c92b13-4586-6726-3862-6a73812a257f` | 1135 | `justify-content: center;     font-size: 1.8rem; }  .contact-card-label {     font-size: 0.68rem;     font-weight: 800;     letter-spacing: 0.12...` |
| 389 | ProceduralSegment | `Segment_L389` | `5907a1dc-cdbb-24a7-2edd-a033ff81bee7` | 1153 | `border-top: 1px solid rgba(0, 0, 0, 0.06);     padding: 3rem 2rem;     text-align: center; }  [data-theme='dark'] .contact-trust {     border-to...` |
| 430 | ProceduralSegment | `Segment_L430` | `391b43af-5e57-b3a6-0bca-c389a4eccfd4` | 1338 | `}  /* ─────────────────────────────────────────────────── */ /* 🏢 About Us Page                                    */ /* ─────────────────────────...` |
| 473 | ProceduralSegment | `Segment_L473` | `736f281d-e086-f3e5-34af-829e8ca317c6` | 1124 | `line-height: 1.8; }  .about-hero .about-hero-tagline {     font-size: 0.95rem;     color: var(--primary);     font-style: italic;     font-weig...` |
| 525 | ProceduralSegment | `Segment_L525` | `dac33a48-2842-7ea5-b22e-ecc619444b19` | 1114 | `list-style: none;     padding: 0;     margin: 1rem 0 0;     display: flex;     flex-direction: column;     gap: 0.55rem; }  .about-list li {...` |
| 570 | ProceduralSegment | `Segment_L570` | `cefaf387-d8b5-1cb3-61e2-72df1800278d` | 1115 | `.about-feature-card:hover {     transform: translateY(-4px);     box-shadow: 0 14px 36px rgba(0, 71, 171, 0.1); }  [data-theme='dark'] .about-fea...` |
| 618 | ProceduralSegment | `Segment_L618` | `df7fa34c-b39a-046b-525d-6f98204c035d` | 1132 | `content: '✓';     color: var(--primary);     font-weight: 700;     font-size: 0.85rem; }  /* Divider between sections */ .about-divider {...` |
| 668 | ProceduralSegment | `Segment_L668` | `ccc03c8d-98b7-b977-bd63-2bb3b81bde40` | 1154 | `transition: opacity 0.2s;     margin: 0 0.4rem; }  .about-cta-btn:hover { opacity: 0.85; }  .about-cta-btn-outline {     display: inline-block;...` |
| 709 | ProceduralSegment | `Segment_L709` | `e8f3bdde-81f6-5f9d-bf7a-fb05460459ca` | 1124 | `}  .promo-badge.gold {     background: linear-gradient(135deg, #b8860b, #daa520);     box-shadow: 0 4px 15px rgba(184, 134, 11, 0.3); }  .promo...` |
| 756 | ProceduralSegment | `Segment_L756` | `8d3995d8-d655-a722-5a23-88b8936edadd` | 1131 | `display: flex;     justify-content: center; }  .visual-wrapper {     position: relative;     width: 100%;     max-width: 600px;     border-rad...` |
| 808 | ProceduralSegment | `Segment_L808` | `5c6fedf2-caa8-9ad1-108c-089f0efb95f5` | 1121 | `font-family: 'Outfit', sans-serif;     color: var(--text-main);     line-height: 1.1;     margin: 0; }  .features-subtitle {     font-size: 1.2...` |
| 857 | ProceduralSegment | `Segment_L857` | `b37f65a7-6e59-c0fd-332d-e0d5ea308c90` | 581 | `font-size: 1.1rem;     margin: 0 0 0.4rem 0;     color: var(--primary);     font-family: 'Outfit', sans-serif; }  .feature-text p {     font-si...` |

### File: `server\features\public-gateway\routes.js` <a name="serverfeaturespublic-gatewayroutesjs"></a>

Total chunks: **3**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `54b9314a-e6df-b924-7d23-9750f5c7801e` | 1226 | `const express = require('express'); const path = require('path'); const db = require('../../db'); const router = express.Router();  // 📁 Static A...` |
| 34 | ProceduralSegment | `Segment_L34` | `2aca2813-a6a2-acc3-94ff-6dfabdc51f24` | 1138 | `db.run(sql, [email, type, instructions, storage_path, 'Pending'], function(err) {         if (err) return res.status(500).json({ error: err.message }...` |
| 55 | ProceduralSegment | `Segment_L55` | `a4701a35-ac69-e731-2390-ecb808ac0c4d` | 222 | `res.status(201).json({ success: true, requestId: this.lastID });     }); });  module.exports = router;` |

### File: `server\features\settings\router.js` <a name="serverfeaturessettingsrouterjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `96a6be5e-66c3-a79f-fdc6-d108a65a1d5d` | 329 | `const express = require('express'); const path = require('path'); const router = express.Router();  router.get('/', (req, res) => {     res.sendF...` |

### File: `server\features\settings\ui\index.html` <a name="serverfeaturessettingsuiindexhtml"></a>

Total chunks: **7**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `8e3251c6-1c12-18c9-1d36-b466f042b696` | 1115 | `<!DOCTYPE html> <html lang="en"> <head>     <meta charset="UTF-8">     <meta name="viewport" content="width=device-width, initial-scale=1.0">...` |
| 25 | ProceduralSegment | `Segment_L25` | `4f5b3bb6-2cec-f735-c397-609382934a96` | 1131 | `align-items: center;             padding: 1.5rem 0;             border-bottom: 1px solid var(--glass-border);         }         .settings-row:last...` |
| 51 | ProceduralSegment | `Segment_L51` | `06e147fd-f79d-252f-6bf2-02b37c930b0d` | 1170 | `}         .back-link { color: var(--text-muted); text-decoration: none; font-size: 0.9rem; transition: color 0.2s; display: inline-block; margin-bott...` |
| 70 | ProceduralSegment | `Segment_L70` | `5395f220-caa0-3488-31de-386d468b56d1` | 1232 | `<button class="lang-btn" id="btn-en">EN</button>                     <button class="lang-btn" id="btn-tr">TR</button>                 </div>...` |
| 89 | ProceduralSegment | `Segment_L89` | `dae4447a-29c0-bed9-31e8-5b49f5fbe351` | 1117 | `</div>                 <span style="font-weight: 700; color: var(--primary);">Turkey / Global</span>             </div>         </div>     </div>...` |
| 118 | ProceduralSegment | `Segment_L118` | `56af6f7a-9f8e-5bdb-809a-e53af9d005ba` | 1126 | `}             if (window.i18n) {                 window.i18n.setLanguage(lang); // persists to localStorage + applies all data-i18n             } e...` |
| 143 | ProceduralSegment | `Segment_L143` | `51a0f855-221b-fff5-6f53-3d805a5aa588` | 709 | `document.getElementById('btn-tr').addEventListener('click', function() { setLang('tr'); });              // Theme toggle             document.getEl...` |

### File: `server\features\vault\controller.js` <a name="serverfeaturesvaultcontrollerjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 3 | Block | `StorageController` | `7d7c732b-07d2-e58a-df11-403feab128f3` | 1990 | `const StorageController = {   getUploadUrl: async (req, res) => {     const { fileName, contentType, caseId } = req.query;     if (!fileName) retur...` |

### File: `server\features\vault\routes.js` <a name="serverfeaturesvaultroutesjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `82f2a9a2-1de9-e2bc-5e19-e6b32207d991` | 372 | `const express = require('express'); const router = express.Router(); const StorageController = require('./controller');  router.get('/upload-url',...` |

### File: `server\features\vault\service.js` <a name="serverfeaturesvaultservicejs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Block | `storage` | `7bb996ad-9783-6743-6bfe-25976a728493` | 182 | `const storage = new Storage({   keyFilename: keyPath,   projectId: process.env.GCP_PROJECT_ID });` |
| 13 | Block | `StorageService` | `e00a2d11-9078-b774-e45f-7c21eaffa455` | 1094 | `const StorageService = {   generateUploadUrl: async (fileName, contentType) => {     const options = {       version: 'v4',       action: 'write',...` |

### File: `server\index.js` <a name="serverindexjs"></a>

Total chunks: **3**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 15 | Block | `upload` | `b2a60d58-7666-ae70-198e-946eb407fb1f` | 541 | `const upload = multer({    storage: multer.memoryStorage(),   limits: { fileSize: 100 * 1024 * 1024 }, // 🛡️ 100MB Size Limit   fileFilter: (req, f...` |
| 30 | Block | `loginLimiter` | `66f5c0c1-72a5-84f2-b4d4-85ccd362386a` | 349 | `const loginLimiter = rateLimit({   windowMs: 15 * 60 * 1000, // 15 minutes   max: 10, // Limit each IP to 10 login attempts per window   message: {...` |
| 60 | Function | `startServers` | `5944b6e2-fed7-7fc0-eff0-3336fbf5b627` | 6728 | `async function startServers() {   try {     // 🏛️ Explicit Database Initialization     const db = require('./db');      // 🛡️ Fail-Safe Environme...` |

### File: `server\kernel.js` <a name="serverkerneljs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 9 | Class | `Kernel` | `93f1bf05-31bf-e17f-cf7d-bba3b04f6e99` | 2549 | `class Kernel {     async boot(app, featuresDir, options = {}) {         const absDir = path.isAbsolute(featuresDir)              ? featuresDir...` |

### File: `tests\View3D_test.js` <a name="testsview3d_testjs"></a>

Total chunks: **2**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 1 | ProceduralSegment | `Segment_L1` | `59502fdb-d247-8199-5a7a-beab2ed669c6` | 1124 | `/**  * 🦷 View3D Integration Test  * Verifies that the modular 3D engine initializes and binds to the global scope.  */  describe('View3D Modular...` |
| 29 | ProceduralSegment | `Segment_L29` | `eb0c25ff-e899-db65-102d-3417a633584b` | 359 | `const mockUrl = 'https://storage.googleapis.com/test-bucket/case_123.stl';         window.View3D.loadSTL = jest.fn();                  window.View3...` |

### File: `tests\clinical_workflow.test.js` <a name="testsclinical_workflowtestjs"></a>

Total chunks: **4**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 8 | Function | `runTest` | `6905720e-c853-a8bd-09e4-749df32a3c11` | 4365 | `async function runTest() {   console.log("🚀 Starting Clinical Workflow E2E Test...");    try {     // --- AUTHENTICATION ---     console.log("\n🔑...` |
| 101 | Function | `login` | `c254c16f-2146-4dc3-e0b1-14a4b6aea387` | 456 | `async function login(email, password) {   const res = await fetch(`${BASE_URL}/auth/login`, {     method: 'POST',     headers: { 'Content-Type': 'a...` |
| 112 | Function | `getUserId` | `0e7eee66-8b62-7885-f01c-d8e73e80e9ad` | 722 | `async function getUserId(token) {     const res = await fetch(`${BASE_URL}/api/health`, { headers: { 'Authorization': `Bearer ${token}` } });     //...` |
| 125 | Function | `getDesignerId` | `4b7530f4-6128-a194-b17e-47173547a796` | 457 | `async function getDesignerId(adminToken, email) {   const res = await fetch(`${BASE_URL}/admin/designers`, {     headers: { 'Authorization': `Bearer...` |

### File: `tests\login.test.js` <a name="testslogintestjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 9 | Function | `runTests` | `7310787d-54b1-ba6a-6729-fd1b82e2d041` | 4305 | `async function runTests() {   let passed = 0;   let failed = 0;    function log(label, success, detail = '') {     const icon = success ? '✅' : '...` |

### File: `tests\migrate_db.js` <a name="testsmigrate_dbjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 3 | Function | `migrate` | `a04dab70-43ab-ef84-d743-c5320fe6958b` | 1275 | `async function migrate() {     console.log("🛠️ Starting Database Migration...");          const columns = [         { name: 'designer_id', type: '...` |

### File: `tests\security.test.js` <a name="testssecuritytestjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Function | `verify` | `a95803a4-6b1b-8e14-1cab-131f0776e767` | 1623 | `async function verify() {     console.log('🛡️ Starting Security Verification...');      // 1. Verify XSS Sanitization     console.log('\n--- 1. XS...` |

### File: `tests\seed_test_users.js` <a name="testsseed_test_usersjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 4 | Function | `seed` | `2d592605-8b0d-bcc6-38b0-03ee15046a28` | 881 | `async function seed() {     console.log("🌱 Seeding Test Identities...");          try {         const pw1 = await bcrypt.hash('dentist', 10);...` |

### File: `tests\test_big_upload.js` <a name="teststest_big_uploadjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 6 | Function | `testLargeUpload` | `b7d1102d-8688-6d3c-6697-0c75a23682eb` | 2070 | `async function testLargeUpload() {     console.log('🚀 Starting Large File Upload Test...');     console.log('--------------------------------------'...` |

### File: `tests\upload.test.js` <a name="testsuploadtestjs"></a>

Total chunks: **8**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 23 | Block | `DENTIST` | `123b7c5b-14f8-643c-63ad-52d3d48a99f6` | 137 | `const DENTIST   = { email: 'dentist@123.com', password: 'admin' };` |
| 31 | Function | `log` | `77d733b2-ef0a-a127-f58e-63640680903b` | 275 | `function log(label, success, detail = '') {     const icon = success ? '✅' : '❌';     console.log(`  ${icon} ${label}${detail ? ' — ' + detail : ''}...` |
| 37 | Function | `section` | `03774ebc-05ce-1b77-a4e7-a67f87fb25e5` | 223 | `function section(title) {     console.log(`\n${'─'.repeat(55)}`);     console.log(`  🧪 ${title}`);     console.log(`${'─'.repeat(55)}`); }` |
| 48 | Function | `createSyntheticFile` | `fb5d6efa-a296-d730-62bd-8069583e56f7` | 690 | `function createSyntheticFile(filename, sizeBytes) {     if (!fs.existsSync(TMP_DIR)) fs.mkdirSync(TMP_DIR, { recursive: true });     const filePath...` |
| 64 | Function | `buildFormData` | `784dc4a4-02ee-2c33-714e-53b942afbfec` | 1065 | `function buildFormData(filePaths, folderName = 'test_uploads') {     const boundary = `----TestBoundary${Date.now()}`;      const parts = [];...` |
| 95 | Function | `getDentistToken` | `42c3b7bb-7bf5-8446-0807-f848c176b893` | 1185 | `async function getDentistToken() {     // Try login first     let res = await fetch(`${BASE_URL}/auth/login`, {         method  : 'POST',...` |
| 127 | Function | `cleanup` | `a02b08a7-3d03-4004-1d10-afd3baec7f12` | 516 | `function cleanup() {     console.log('\n🧹 Cleaning up synthetic files...');     for (const fp of createdFiles) {         if (fs.existsSync(fp)) {...` |
| 143 | Function | `runTests` | `29e10808-3182-43ed-e3dd-fe71ee42e7ca` | 10227 | `async function runTests() {     console.log('\n🦷 CAD Dental Platform — Upload Test Suite');     console.log('='.repeat(55));     console.log(`  Tar...` |

### File: `tests\verify_logins.js` <a name="testsverify_loginsjs"></a>

Total chunks: **1**

| Line | Type | Name | UUID | Size (B) | Snippet |
| --- | --- | --- | --- | --- | --- |
| 5 | Function | `testLogins` | `aa9721d1-ff3e-a047-bee6-6a5c5484f5a8` | 1774 | `async function testLogins() {     console.log('🚀 Starting Login Verification Test...');     console.log('--------------------------------------');...` |

