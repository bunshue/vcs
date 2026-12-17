using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Windows.Forms;

using System.IO;  // for Directory, StreamReader, SearchOption
using System.Xml.Serialization;
using System.Management;
using System.Collections;  // for ArrayList
using System.Diagnostics;  // for Stopwatch
using System.Runtime.InteropServices;   //for DllImport, Marshal, StructLayout
using System.Text.RegularExpressions;
using Microsoft.VisualBasic.FileIO;  // for 刪除檔案(使用資源回收筒)

//using MediaInfoNET; 不要用
using System.Globalization; //for CultureInfo
using System.Threading;

/*
使用MediaInfo獲取視頻或音頻的屬性
MediaInfo:	http://mediainfo.sourceforge.net/
把：
MediaInfoNET_v1.0_Binaries.7z裏面的：
MediaInfo.dll
MediaInfoNET.dll
放在 \bin\Debug 裏。
參考/加入參考/瀏覽/選取\bin\Debug\MediaInfoNET.dll
專案加入 MediaInfo.dll, 屬性選擇 有更新時才複製
加入命名空間  using MediaInfoNET;
*/

/*
磁碟類型DriveType
DriveType.Removable = 2,  // 抽取式存放裝置，例如軟碟機或 USB 快閃磁碟機。
DriveType.Fixed = 3,  // 固定式磁碟。
DriveType.Network = 4,  // 網路磁碟機。
DriveType.CDRom = 5,  // 光碟機，例如 CD 或 DVD-ROM。
DriveType.Ram = 6, //  RAM 磁碟。
*/

namespace vcs_DiskDirectoryFile1
{
    public partial class Form1 : Form
    {
        [DllImport("kernel32.dll")]
        private static extern bool GetDiskFreeSpaceEx(string lpDirectoryName, out ulong lpFreeBytesAvailable, out ulong lpTotalNumberOfBytes, out ulong lpTotalNumberOfFreeBytes);

        List<String> old_search_path = new List<String>();  //預設搜尋路徑
        List<String> old_search_pattern = new List<String>();  //預設搜尋關鍵字
        bool flag_search_folders_all = false;  // 找最底層 全資料夾 for 圖片整理
        bool flag_search_folders_empty = false;  // 找最底層 空資料夾
        bool flag_search_folders_small = false;  // 找最底層 小資料夾
        bool flag_search_files_big = false;  // 找大檔案
        bool flag_search_files_small = false;  // 找小檔案
        bool flag_search_files_good = false;  // 找優檔案
        bool flag_search_files_same0 = false;  // 找相同檔案, 完整檔名
        bool flag_search_files_same1 = false;  // 找相同檔案, 模糊檔名
        bool flag_search_files_same2 = false;  // 找相同檔案, 完整容量
        bool flag_search_files_same3 = false;  // 找相同檔案, 模糊容量

        private const int SEARCH_MODE_VCS = 0x00;	    //search vcs code, 搜尋vcs內的關鍵字
        private const int SEARCH_MODE_PYTHON = 0x01;	//search python code, 搜尋python內的關鍵字
        int search_mode = SEARCH_MODE_VCS;

        string result_str = string.Empty;
        bool flag_show_30_message = false;

        bool flag_export_dir = false;  // 找資料夾, 全/空/小
        bool flag_export_file = false;  // 匯出檔名
        bool flag_export_video = false;  // 找影片檔
        bool flag_export_katfile = false;  // 匯出Katfile
        bool flag_search_text_mode = false;  // 搜尋文字模式
        bool flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
        bool flag_auto_rename_file_mode = false;  // 自動修正檔名模式

        string some_text = "白日依山盡，黃河入海流。 欲窮千里目，更上一層樓。";
        string filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
        string foldername = @"D:\_git\vcs\_1.data\______test_files1\";
        string search_foldername = string.Empty;
        string vcs_foldername = string.Empty;
        string python_foldername = string.Empty;
        string doc_foldername = string.Empty;
        string video_player_path = String.Empty;
        string text_editor_path = String.Empty;
        string python_editor_path = String.Empty;
        string winmerge_path = String.Empty;
        string search_path = @"D:\_git\vcs\_2.vcs";
        string default_vcs_path = @"D:\_git\vcs\_2.vcs";
        string default_python_path = @"D:\_git\vcs\_4.python";
        string tb_foldername_text_old = string.Empty;
        string tb_filename_text_old = string.Empty;
        string tb_foldername1_text_old = string.Empty;
        string tb_search_text_old = string.Empty;
        string tb_search_pattern_text_old = string.Empty;
        string tb_limit_min_text_old = string.Empty;
        string tb_limit_max_text_old = string.Empty;
        string foldername_old = string.Empty;
        int current_index_listView = 0;
        int tab_control_index = 0;

        int filesize_min = 0;  // 搜尋 資料夾/檔案 的下限
        int filesize_max = 0;  // 搜尋 資料夾/檔案 的上限
        int lv_dir_cw0 = 0;
        int lv_file_cw0 = 0;
        int lv_file_cw1 = 0;
        int lv_file_cw2 = 0;
        int lv_file_cw3 = 0;
        int lv_video_cw0 = 0;
        int lv_video_cw1 = 0;
        int lv_video_cw2 = 0;
        int lv_video_cw3 = 0;
        int lv_video_cw4 = 0;
        int lv_video_cw5 = 0;
        int lv_rename_dir_cw0 = 0;
        int lv_rename_dir_cw1 = 0;
        int lv_rename_file_cw0 = 0;
        int lv_rename_file_cw1 = 0;

        const Int64 TB = (Int64)GB * 1024;//定義TB的計算常量
        const int GB = 1024 * 1024 * 1024;//定義GB的計算常量
        const int MB = 1024 * 1024;//定義MB的計算常量
        const int KB = 1024;//定義KB的計算常量
        public string ByteConversionTBGBMBKB(Int64 size)
        {
            if (size < 0)
                return "不合法的數值";
            else if (size / TB >= 1024)//如果目前Byte的值大於等於1024TB
                return "無法表示";
            else if (size / TB >= 1)//如果目前Byte的值大於等於1TB
                return (Math.Round(size / (float)TB, 2)).ToString() + " TB";//將其轉換成TB
            else if (size / GB >= 1)//如果目前Byte的值大於等於1GB
                return (Math.Round(size / (float)GB, 2)).ToString() + " GB";//將其轉換成GB
            else if (size / MB >= 1)//如果目前Byte的值大於等於1MB
                return (Math.Round(size / (float)MB, 2)).ToString() + " MB";//將其轉換成MB
            else if (size / KB >= 1)//如果目前Byte的值大於等於1KB
                return (Math.Round(size / (float)KB, 2)).ToString() + " KB";//將其轉換成KB
            else
                return size.ToString() + " Byte";//顯示Byte值
        }

        public string TimeConversion(Int64 seconds)
        {
            if (seconds < 0)
            {
                return "不合法的數值";
            }
            else if (seconds < 60)
            {
                return seconds.ToString("D2") + " 秒";
            }
            else if (seconds < 60 * 60)
            {
                return (seconds / 60).ToString("D2") + " 分 " + (seconds % 60).ToString("D2") + " 秒";
            }
            else if (seconds < 60 * 60 * 24)
            {
                return (seconds / 60 / 60).ToString("D2") + " 時 " + ((seconds % 3600) / 60).ToString("D2") + " 分 " + (seconds % 60).ToString("D2") + " 秒";
            }
            else
            {
                return (seconds / 60 / 60 / 24).ToString() + " 天 " + ((seconds % (60 * 60 * 24)) / 60 / 60).ToString("D2") + " 時 " + ((seconds % 3600) / 60).ToString("D2") + " 分 " + (seconds % 60).ToString("D2") + " 秒";
            }
        }

        public class MyFileInfo
        {
            public string filename;
            public string fullfilename;
            public string shortfilename;
            public string seriesname;
            public string filepath;
            public string fileextension;
            public long filesize;

            public int video_width;
            public int video_height;
            public int video_fps;
            public int video_duration;

            //自動修改檔名 資料夾名
            public string name_old;
            public string name_new;

            public MyFileInfo()  // 增加一個無參數建構函式, 為了類別物件存檔讀檔用
            {

            }

            public MyFileInfo(string name_old, string name_new)
            {
                this.name_old = name_old;
                this.name_new = name_new;
            }

            /*
            public MyFileInfo(string n, string p, string e, long s)
            {
                this.filename = n;
                this.filepath = p;
                this.fileextension = e;
                this.filesize = s;
            }

            public MyFileInfo(string n, string fn, string sn, string p, string e, long s)
            {
                this.filename = n;
                this.fullfilename = fn;
                this.shortfilename = sn;
                this.filepath = p;
                this.fileextension = e;
                this.filesize = s;
            }
            */
            //影片用
            public MyFileInfo(string n, string sn, string ss, string p, string e, long s, int w, int h, int f, int d)
            {
                this.filename = n;
                this.shortfilename = sn;
                this.seriesname = ss;
                this.filepath = p;
                this.fileextension = e;
                this.filesize = s;

                this.video_width = w;
                this.video_height = h;
                this.video_fps = f;
                this.video_duration = d;
            }
        }

        public class MyFolderInfo
        {
            public string foldername;
            public string folderpath;
            public long foldersize;
            public MyFolderInfo(string n, string p, long s)
            {
                this.foldername = n;
                this.folderpath = p;
                this.foldersize = s;
            }
        }

        //不用宣告長度的陣列(Array)
        // 宣告fileinfos 為List
        // 以下List 裡為MyFileInfo 型態
        List<MyFileInfo> fileinfos = new List<MyFileInfo>();  // 檔案, 一般檔案/影片檔案
        List<MyFileInfo> fileinfos_match = new List<MyFileInfo>();  // 尋找相同檔案
        List<MyFolderInfo> folderinfos = new List<MyFolderInfo>();  // 資料夾 TBD

        //全部
        //Int64 total_folders = 0;  //所有的資料夾個數 TBD
        Int64 total_files = 0;  // 所有的檔案個數
        Int64 total_size = 0;  // 所有的檔案大小

        //資料夾
        Int64 folder_folders = 0;  // 資料夾內的資料夾個數
        Int64 folder_files = 0;  // 資料夾內的檔案個數
        Int64 folder_size = 0;  // 資料夾內的檔案大小

        Int64 folder_total = 0;  // 最底層 全 資料夾 個數
        Int64 folder_empty = 0;  // 最底層 空 資料夾 個數
        Int64 folder_small = 0;  // 最底層 小 資料夾 個數

        int size_limit_min = 0;  // 搜尋 資料夾/檔案 的下限
        int size_limit_max = 0;  // 搜尋 資料夾/檔案 的上限

        string message = string.Empty;

        string[,] person = null;

        public Form1()
        {
            InitializeComponent();
        }

        private void Form1_Load(object sender, EventArgs e)
        {
            //C# 跨 Thread 存取 UI
            //Form1.CheckForIllegalCrossThreadCalls = false;  //解決跨執行緒控制無效	same
            Control.CheckForIllegalCrossThreadCalls = false;//忽略跨執行緒錯誤

            // 操作模式
            bool operation_mode = Properties.Settings.Default.flag_operation_mode;
            cb_operation_mode.Checked = operation_mode;
            if (operation_mode == true)
            {
                show_item_location_my_file_manager();
            }
            else
            {
                show_item_location();
            }

            //------------------------------------------------------------  # 60個

            listView_dir.View = View.Details;  // 定義列表顯示的方式
            listView_dir.FullRowSelect = true;  // 整行一起選取
            listView_dir.GridLines = true;
            listView_dir.Clear();
            listView_dir.MouseClick += new MouseEventHandler(listView_dir_MouseClick);
            listView_dir.MouseDoubleClick += new MouseEventHandler(listView_dir_MouseDoubleClick);
            listView_dir.ColumnClick += new ColumnClickEventHandler(listView_dir_ColumnClick);

            listView_file.View = View.Details;  // 定義列表顯示的方式
            listView_file.FullRowSelect = true;  // 整行一起選取
            listView_file.GridLines = true;
            listView_file.Clear();
            listView_file.MouseClick += new MouseEventHandler(listView_file_MouseClick);
            listView_file.MouseDoubleClick += new MouseEventHandler(listView_file_MouseDoubleClick);
            listView_file.ColumnClick += new ColumnClickEventHandler(listView_file_ColumnClick);

            listView_video.View = View.Details;  // 定義列表顯示的方式
            listView_video.FullRowSelect = true;  // 整行一起選取
            listView_video.GridLines = true;
            listView_video.Clear();
            listView_video.MouseClick += new MouseEventHandler(listView_video_MouseClick);
            listView_video.MouseDoubleClick += new MouseEventHandler(listView_video_MouseDoubleClick);
            listView_video.ColumnClick += new ColumnClickEventHandler(listView_video_ColumnClick);

            listView_rename_dir.View = View.Details;  // 定義列表顯示的方式
            listView_rename_dir.FullRowSelect = true;  // 整行一起選取
            listView_rename_dir.GridLines = true;
            listView_rename_dir.Clear();
            listView_rename_dir.MouseClick += new MouseEventHandler(listView_rename_dir_MouseClick);
            listView_rename_dir.MouseDoubleClick += new MouseEventHandler(listView_rename_dir_MouseDoubleClick);
            listView_rename_dir.ColumnClick += new ColumnClickEventHandler(listView_rename_dir_ColumnClick);

            listView_rename_file.View = View.Details;  // 定義列表顯示的方式
            listView_rename_file.FullRowSelect = true;  // 整行一起選取
            listView_rename_file.GridLines = true;
            listView_rename_file.Clear();
            listView_rename_file.MouseClick += new MouseEventHandler(listView_rename_file_MouseClick);
            listView_rename_file.MouseDoubleClick += new MouseEventHandler(listView_rename_file_MouseDoubleClick);
            listView_rename_file.ColumnClick += new ColumnClickEventHandler(listView_rename_file_ColumnClick);

            richTextBox1.SelectionChanged += new EventHandler(richTextBox1_SelectionChanged);

            //------------------------------------------------------------  # 60個

            filesize_min = Properties.Settings.Default.filesize_min;  // 搜尋 資料夾/檔案 的下限
            filesize_max = Properties.Settings.Default.filesize_max;  // 搜尋 資料夾/檔案 的上限
            video_player_path = Properties.Settings.Default.video_player_path;
            text_editor_path = Properties.Settings.Default.text_editor_path;
            python_editor_path = Properties.Settings.Default.python_editor_path;
            winmerge_path = Properties.Settings.Default.winmerge_path;
            vcs_foldername = Properties.Settings.Default.vcs_foldername;
            python_foldername = Properties.Settings.Default.python_foldername;
            doc_foldername = Properties.Settings.Default.doc_foldername;
            search_foldername = Properties.Settings.Default.search_path;
            cb_limit_min.Checked = Properties.Settings.Default.flag_check_filesize_min;
            cb_limit_max.Checked = Properties.Settings.Default.flag_check_filesize_max;
            cb_search_big_files.Checked = Properties.Settings.Default.flag_find_big_files;  // 大
            cb_search_small_files.Checked = Properties.Settings.Default.flag_find_small_files;  // 小
            cb_search_good_files.Checked = Properties.Settings.Default.flag_find_good_files;  // 優
            cb_search_same_files0.Checked = Properties.Settings.Default.flag_find_same_files0;  // 同
            cb_search_same_files1.Checked = Properties.Settings.Default.flag_find_same_files1;  // 同
            cb_search_same_files2.Checked = Properties.Settings.Default.flag_find_same_files2;  // 同
            cb_search_same_files3.Checked = Properties.Settings.Default.flag_find_same_files3;  // 同
            cb_search_folders_all.Checked = Properties.Settings.Default.flag_search_folders_all;  // 全
            cb_search_folders_empty.Checked = Properties.Settings.Default.flag_search_folders_empty;  // 空
            cb_search_folders_small.Checked = Properties.Settings.Default.flag_search_folders_small;  // 小
            lv_dir_cw0 = Properties.Settings.Default.lv_dir_cw0;
            lv_file_cw0 = Properties.Settings.Default.lv_file_cw0;
            lv_file_cw1 = Properties.Settings.Default.lv_file_cw1;
            lv_file_cw2 = Properties.Settings.Default.lv_file_cw2;
            lv_file_cw3 = Properties.Settings.Default.lv_file_cw3;
            lv_video_cw0 = Properties.Settings.Default.lv_video_cw0;
            lv_video_cw1 = Properties.Settings.Default.lv_video_cw1;
            lv_video_cw2 = Properties.Settings.Default.lv_video_cw2;
            lv_video_cw3 = Properties.Settings.Default.lv_video_cw3;
            lv_video_cw4 = Properties.Settings.Default.lv_video_cw4;
            lv_video_cw5 = Properties.Settings.Default.lv_video_cw5;
            lv_rename_dir_cw0 = Properties.Settings.Default.lv_rename_dir_cw0;
            lv_rename_dir_cw1 = Properties.Settings.Default.lv_rename_dir_cw1;
            lv_rename_file_cw0 = Properties.Settings.Default.lv_rename_file_cw0;
            lv_rename_file_cw1 = Properties.Settings.Default.lv_rename_file_cw1;

            tab_control_index = Properties.Settings.Default.tab_control_index;
            tabControl1.SelectedIndex = tab_control_index;

            tb_limit_min.Text = filesize_min.ToString();  // 搜尋 資料夾/檔案 的下限
            tb_limit_max.Text = filesize_max.ToString();  // 搜尋 資料夾/檔案 的上限

            if (Directory.Exists(vcs_foldername) == false)
            {
                vcs_foldername = "";
            }

            if (Directory.Exists(python_foldername) == false)
            {
                python_foldername = "";
            }

            if (Directory.Exists(doc_foldername) == false)
            {
                doc_foldername = "";
            }

            if (Directory.Exists(search_foldername) == true)
            {
                tb_foldername1.Text = search_foldername;
                tb_foldername1_text_old = search_foldername;
            }
            else
            {
                tb_foldername1.Text = "";
                tb_foldername1_text_old = "";
            }

            if (System.IO.File.Exists(Properties.Settings.Default.video_player_path) == false)
            {
                richTextBox1.Text += "播放影片程式不存在 : " + Properties.Settings.Default.video_player_path + ", 使用Windows預設播放影片程式\n";
                video_player_path = String.Empty;
            }

            if (System.IO.File.Exists(Properties.Settings.Default.text_editor_path) == false)
            {
                richTextBox1.Text += "文字編輯程式不存在 : " + Properties.Settings.Default.text_editor_path + ", 使用Windows預設文字編輯程式\n";
                text_editor_path = String.Empty;
            }

            if (System.IO.File.Exists(Properties.Settings.Default.python_editor_path) == false)
            {
                richTextBox1.Text += "python編輯程式不存在 : " + Properties.Settings.Default.python_editor_path + ", 使用Windows預設文字編輯程式\n";
                python_editor_path = String.Empty;
            }

            if (System.IO.File.Exists(Properties.Settings.Default.winmerge_path) == false)
            {
                richTextBox1.Text += "winmerge程式不存在 : " + Properties.Settings.Default.winmerge_path + ", 使用Windows預設文字編輯程式\n";
                winmerge_path = String.Empty;
            }

            string search_foldernames = Properties.Settings.Default.search_foldernames;
            string search_patterns = Properties.Settings.Default.search_patterns;

            //------------------------------------------------------------  # 60個

            //listBox屬性
            listBox1.SelectionMode = SelectionMode.MultiExtended;
            listBox1.HorizontalScrollbar = true;
            listBox_search.SelectionMode = SelectionMode.MultiExtended;
            listBox_search.HorizontalScrollbar = true;

            //------------------------------  # 30個

            old_search_path.Clear();  //預設搜尋路徑

            string PATH = Properties.Settings.Default.search_foldernames;
            //richTextBox1.Text += "PATH = " + PATH + "\n";

            string[] path = PATH.Split(';');

            foreach (string p in path)
            {
                if (p.Length > 0)
                {
                    if (Directory.Exists(p) == true)
                    {
                        // path 是個 資料夾
                        //richTextBox1.Text += "加入路徑 : " + p + "\n";
                        old_search_path.Add(p);
                    }
                    else
                    {
                        richTextBox1.Text += "搜尋預設路徑不存在 : " + p + "\tskip\n";
                    }
                }
            }

            // 可用foreach 取出List 裡的值
            //richTextBox1.Text += "\n可用foreach 取出List 裡的值\n";
            this.listBox1.Items.Clear();
            foreach (string sss in old_search_path)
            {
                //richTextBox1.Text += "add " + sss + "\n";
                listBox1.Items.Add(sss);
            }

            //------------------------------  # 30個

            old_search_pattern.Clear();  //預設搜尋關鍵字

            string patterns = Properties.Settings.Default.search_patterns;
            //richTextBox1.Text += "patterns = " + patterns + "\n";

            string[] pattern = patterns.Split(';');

            foreach (string p in pattern)
            {
                if (p.Length > 0)
                {
                    //richTextBox1.Text += "加入關鍵字 : " + p + "\n";
                    old_search_pattern.Add(p);
                }
            }

            // 可用foreach 取出List 裡的值
            //richTextBox1.Text += "\n可用foreach 取出List 裡的值\n";
            this.listBox_search.Items.Clear();
            foreach (string sss in old_search_pattern)
            {
                //richTextBox1.Text += "add " + sss + "\n";
                listBox_search.Items.Add(sss);
            }

            //------------------------------------------------------------  # 60個

            HDD_Scan();  // 搜尋本機磁碟

            //------------------------------------------------------------  # 60個

            person = new string[,]
            {
                //雷同的 //前長後短
                { "1111a", "神波多一花", "かみはたいちか", "Kamuhata Ichika"},
                { "1111b", "星宮一花", "ほしみやいちか", "Hoshimiya Ichika"},
                { "kaede1", "松島かえで", "まつしまかえで", "Matsushima Kaede"},
                { "kaede2", "冬月かえで", "ふゆつきかえで", "Fuyutsuki Kaede"},
                { "karen1", "楓カレン", "かえでかれん", "Kaede Karen"},
                { "karen2", "楪カレン", "ゆずりはかれん", "Yuzuriha Karen"},
                { "karen3", "小暮カレン", "こぐれかれん", "kogure karen"},
                { "sayuri", "葉山さゆり", "はやまさゆり", "Hayama Sayuri"},
                { "yuri1", "紗々原ゆり", "ささはらゆり", "Sasahara Yuri"},
                { "yuri2", "広瀬ゆり", "ひろせゆり", "Hirose Yuri"},
                { "kanna1", "今井栞菜", "いまいかんな", "Imai Kanna"},
                { "kanna2", "美咲かんな", "みさきかんな", "Misaki kanna"},
                { "kanna3", "藤かんな", "ふじかんな", "Fuji Kanna"},
                { "yuko1", "小野夕子", "おのゆうこ", "Ono Yuko"},  // = 葵(S1)", "あおい", "Aoi"},
                { "yuko2", "白木優子", "しらきゆうこ", "Shiraki Yuko"},
                { "ran1", "松野蘭", "まつのらん", "Matsuno Ran"},
                { "ran2", "藤井蘭々", "ふじいらんらん", "Fujii Ranran"},  // = 蜜美杏", "みつみあん", "Mitsumi An"},mma
                { "mma", "藤井蘭々", "ふじいらんらん", "Fujii Ranran"},  // = 蜜美杏", "みつみあん", "Mitsumi An"},mma
                { "iaoi", "一乃あおい", "いちのあおい", "Ichino Aoi"},
                { "taoi", "葵つかさ", "あおいつかさ", "Aoi Tsukasa"},
                { "yaoi", "葵百合香", "あおいゆりか", "Aoi Yurika"},
                { "sayaka", "友田彩也香", "ともださやか", "Tomoda Sayaka"},
                { "ayaka", "武藤あやか", "むとうあやか", "Mutou Ayaka"},
                { "arina", "新ありな", "あらたありな", "Arata Arina"},
                { "rinne", "rinne", "rinne", "rinne"},  // dddddd
                { "rin", "東凛", "あずまりん", "Azuma Rin"},
                { "fsmai", "藤咲まい", "ふじさきまい", "Huzisaki Mai"},
                { "mai", "神菜美まい", "かなみまい", "Kanami Mai"},
                { "sma", "鈴村あいり", "すずむらあいり", "Suzumura Airi"},
                { "kksmr", "黒川すみれ", "くろかわすみれ", "Kurokawa Sumire"},
                { "misaki", "岬ななみ", "みさきななみ", "misaki nanami"},
                { "saki", "奥田咲", "おくださき", "Okuda Saki"},
                { "maki", "北条麻妃", "ほうじょうまき", "Houzyou Maki"},
                { "taki", "瀧本雫葉", "たきもとしずは", "Takimoto Shizuha"},
                { "akiho", "吉沢明歩", "よしざわあきほ", "Yoshizawa Akiho"},
                { "aki", "佐々木あき", "ささきあき", "Sasaki Aki"},
                { "nonoka", "野々花さわ", "ののかさわ", "Nonoka Sawa"},  // =冨永ののか", "とみながののか", "Tominaga Nonoka"},
                { "non", "野々浦暖", "ののうらのん", "Nonoura Non"},  // 共用
                { "non", "小花のん", "おはなのん", "Ohana Non"},  // 共用
                { "mito", "水戸かな", "みとかな", "Mito Kana"},
                { "fumino", "沙月ふみの", "さつきふみの", "Satsuki Fumino"},
                { "mino", "美乃すずめ", "みのすずめ", "Mino Suzume"},

                //舊的當疑問的。
                { "kanna", "舊的當疑問的1", "舊的當疑問的", "舊的當疑問的"},
                { "karen", "舊的當疑問的2", "舊的當疑問的", "舊的當疑問的"},
                { "hsyr", "舊的當疑問的3", "舊的當疑問的", "舊的當疑問的"},
                { "ran", "舊的當疑問的4", "舊的當疑問的", "舊的當疑問的"},
                { "1111", "舊的當疑問的5", "舊的當疑問的", "舊的當疑問的"},
                { "yuri", "舊的當疑問的6", "舊的當疑問的", "舊的當疑問的"},
                { "aoi", "舊的當疑問的7", "舊的當疑問的", "舊的當疑問的"},
                { "yuko", "舊的當疑問的8", "舊的當疑問的", "舊的當疑問的"},
                { "yuuko", "舊的當疑問的9", "舊的當疑問的", "舊的當疑問的"},
                { "kaede", "舊的當疑問的12", "舊的當疑問的", "舊的當疑問的"},
                { "anna", "杏奈", "あんな", "Anna"},
              
               //數字的
                { "3333", "三上悠亜", "みかみゆあ", "Mikami Yua"},
                { "4444", "小湊よつ葉", "こみなとよつは", "Kominato Yotsuha"},
                { "5555", "五日市芽依", "いつかいちめい", "Itsukaichi Mei"},
                { "5050", "五十嵐清華", "いがらしきよか", "Igarashi Kiyoka"},
                { "7777", "七ツ森りり", "ななつもりりり", "Nanatsumori Riri"},
                { "8888", "八掛うみ", "やつがけうみ", "Yatugake Umi"},
                { "8rin", "八蜜凛", "はちみつりん", "Hachimitsu Rin"},
                { "9999", "九重かんな", "ここのえかんな", ""},
                { "9999", "九条みちる", "くじょうみちる", "Kujo Michiru"},
                { "1010", "十束るう", "るう", "RUU"},

                //優優的
                { "asami", "小川あさ美", "おがわあさみ", "Ogawa Asami"},
                { "miu", "白峰ミウ", "しろみねみう", "Shiromine Miu"},
                { "3ne", "三澄寧々", "みすみねね", "Misumi Nene"},
                { "kotone", "雨宮琴音", "あまみやことね", "Amamiya Kotone"},
                { "uto", "鈴乃ウト", "すずのうと", "Suzuno Uto"},
                { "uta", "三佳詩", "みよしうた", "Miyoshi Uta"},
                { "ito", "伊藤聖夏", "いとうせな", "Ito Sena"},
                { "南波明花", "南波明花", "なんばはるか", "Namba Haruka"},
                { "kurara", "愛世くらら", "まなせくらら", "Manase Kurara"},
                { "yuna", "椎名ゆな", "しいなゆな", "Shiina Yuna"},
                { "ayami", "森あやみ", "もりあやみ", "Mori Ayami"},  // 共用
                { "ayami", "池田あやみ", "いけだあやみ", "Ikeda Ayami"},  // 共用
                { "遠野夏生", "遠野夏生", "とおのなつき", "Toono Natsuki"},
                { "saeko", "松下紗栄子", "まつしたさえこ", "Matsushita Saeko"},
                { "maria", "愛音まりあ", "あいねまりあ", "Aine Maria"},
                { "yama", "山岸あや花", "やまぎしあやか", "Yamagishi Ayaka"},
                { "kiho", "金松季歩", "かねまつきほ", "Kanematsu Kiho"},
                { "aiba", "相葉美沙子", "あいばみさこ", "Aiba Misako"},
                { "朝霧メイサ", "朝霧メイサ", "あさぎりめいさ", "Asagiri Meisa"},
                { "mion", "園田みおん", "そのだみおん", "Sonoda Mion"},
                { "mihi", "三比菜々美", "みひななみ", "Mihi Nanami"},
                { "芦名ユリア", "芦名ユリア", "あしなゆりあ", "Ashina Yuria"},
                { "ririko", "木下凛々子", "きのしたりりこ", "Kinoshita Ririko"},
                { "riko", "宮瀬リコ", "みやせりこ", "miyase riko"},
                { "sawa", "恵さわ", "めぐみさわ", "Megumi Sawa"},
                { "nozomi", "麻生希", "あそうのぞみ", "Aso Nozomi"},
                //三字簡寫
                { "mth", "明日葉みつは", "あしたばみつは", "Ashitaba Mitsuha"},
                { "mha", "水端あさみ", "みずはたあさみ", "Mizuhata Asami"},
                { "nma", "新村あかり", "にいむらあかり", "Niimura Akari"},
                { "azm", "相沢みなみ", "あいざわみなみ", "Aizawa Minami"},
                { "kjm", "小島みなみ", "こじまみなみ", "Kojima Minami"},
                { "jgj", "神宮寺ナオ", "じんぐうじなお", "Zinguuzi Nao"},
                { "mos", "松岡すず", "まつおかすず", "Matsuoka Suzu"},
                { "hkm", "初川みなみ", "はつかわみなみ", "Hatsukawa Minami"},
                { "kma", "小松杏", "こまつあん", "Komatsu An"},
                { "nmm", "仲村みう", "なかむらみう", "Nakamura Miu"},
                { "amt", "天海つばさ", "あまみつばさ", "Amami Tubasa"},
                { "aks", "天川そら", "あまかわそら", "Amakawa Sora"},

                //三字
                { "yui", "波多野結衣", "はたのゆい", "Hatano Yui"},
                { "ryo", "愛弓りょう", "あゆみりょう", "Ayumi Ryo"},
                { "rei", "神木麗", "かみきれい", "Kamiki Rei"},
                { "smr", "水川スミレ", "みずかわすみれ", "Mizukawa Sumire"}, //=水稀みり(みずきみり)=百多えみり
                { "ksk", "妃ひかり", "きさきひかり", "Kisaki Hikari"},  // queen
                { "nao", "若菜奈央", "わかななお", "Wakana Nao"},
                { "mio", "君島みお", "きみじまみお", "Kimizima Mio"},
                { "moe", "天使もえ", "あまつかもえ", "Amatsuka Moe"},
                { "rio", "朝妃りお", "あさひりお", "Asahi Rio"},  //=朝日りお
                { "ria", "愛才りあ", "あいせりあ", "Aise Ria"},
                { "tia", "ティア", "てぃあ", "Tia"},
                
                //BBBB
                { "julia", "JULIA", "じゅりあ", "Julia"},
                { "suzu", "本庄鈴", "ほんじょうすず", "Honjo Suzu"},
                { "riho", "藤森里穂", "ふじもりりほ", "Fujimori Riho"},
                { "夏目響", "夏目響", "なつめひびき", "Natsume Hibiki"},
                { "mori", "森日向子", "もりひなこ", "Mori Hinako"},
                { "kana", "森沢かな", "もりさわかな", "Morisawa kana"},
                { "airi", "希島あいり", "きじまあいり", "Kijima Airi"},
                { "jessica", "希崎ジェシカ", "きざきじぇしか", "Kizaki Jessica"},
                { "akari", "明里つむぎ", "あかりつむぎ", "Akari Tsumugi"},
                { "白咲りの", "白咲りの", "しろさきりの", "Shirosaki Rino"},
                { "立花瑠莉", "立花瑠莉", "たちばなるり", "Tachibana Ruri"},  //同上
                { "fuua", "楓ふうあ", "かえでふうあ", "Kaede Fuua"},
                { "honami", "葉月保奈美", "はづきほなみ", "Hazuki Honami"},
                { "静河真理子", "静河真理子", "しずかわまりこ", "Shizukawa Mariko"},
                { "鈴木麻奈美", "鈴木麻奈美", "すずきまなみ", "Suzuki Manami"},
                { "alice", "美雪ありす", "みゆきありす", "Miyuki Arisu"},
                { "reira", "愛咲れいら", "あいさきれいら", "Aisaki Reira"},  //=原千尋
                { "anri", "鈴木杏里", "すずきあんり", "Suzuki Anri"},
                { "mina", "北野未奈", "きたのみな", "Kitano Mina"},
                { "北川遥", "北川遥", "きたがわはるか", "Kitagawa Haruka"},
                { "蒼乃美月", "蒼乃美月", "あおのみづき", "Aono Mizuki"},
                { "黒木奈美", "黒木奈美", "くろきなみ", "Kuroki Nami"},
                { "静河", "静河真理子", "しずかわまりこ", "Shizukawa Mariko"},
                //CCCC
                { "mina", "北野未奈", "きたのみな", "Kitano Mina"},
                { "ruisa", "都月るいさ", "とつきるいさ", "Totuki Ruisa"},
                { "倉木華", "倉木華", "くらきはな", "Kuraki Hana"},
                { "mary", "橘メアリー", "たちばなめありー", "Tachibana Mary"},
                { "二階堂美雨", "二階堂美雨", "にかいどうみう", "Nikaidou Miu"},
                { "akane", "あかね麗", "あかねうらら", "Akane Urara"},  //=二階堂麗", "にかいどううらら", "Nikaidou Urara"},
                { "2222", "あかね麗", "あかねうらら", "Akane Urara"},  //=二階堂麗", "にかいどううらら", "Nikaidou Urara"}, //2222=二階堂麗(舊)=あかね麗(新)
                { "塩見彩", "塩見彩", "しおみあや", "Shiomi Aya"},
                { "渋谷華", "渋谷華", "しぶやはな", "Shibuya Hana"},
                { "remu", "涼森れむ", "すずもりれむ", "Suzumori Remu"},
                { "nene", "吉高寧々", "よしたかねね", "Yoshitaka Nene"},
                { "maron", "夏花まろん", "なつきまろん", "Natsuki Maron"}, //=夏希まろん", "なつきまろん", "Natsuki Maron"},
                { "めぐり", "めぐり", "めぐり", "Meguri"},
                { "大槻ひびき", "大槻ひびき", "おおつきひびき", "Ootsuki Hibiki"},
                { "水川潤", "水川潤", "みずかわじゅん", "Mizukawa Jun"},
                { "橘京花", "橘京花", "たちばなきょうか", "Tachibana Kyoka"},
                { "miho", "通野未帆", "とおのみほ", "Tohno Miho"},
                { "yuma", "佐野ゆま", "さのゆま", "Sano Yuma"},
                //{ "yuka/yuuka", "大島優香", "おおしまゆうか", "Ooshima Yuuka"},
                { "mizuno", "水野優香", "みずのゆうか", "Mizuno Yuuka"},
                { "多田有花", "多田有花", "ただゆうか", "Tada Yuuka"},
                { "reika", "橋本れいか", "はしもとれいか", "Hasimoto Reika"},
                { "amiri", "斎藤あみり", "さいとうあみり", "Saito Amiri"},
                { "mitani", "美谷朱音", "みたにあかね", "Mitani Akane"},
                { "megumi", "目黒めぐみ", "めぐろめぐみ", "Meguro Megumi"},
                { "hayashi", "林ゆな", "はやしゆな", "Hayashi Yuna"},
                { "岬さくら", "岬さくら", "みさきさくら", "Misaki Sakura"},
                { "長谷川栞", "長谷川栞", "はせがわしおり", "Hasegawa Shiori"},
                { "tina", "七海ティナ", "ななみてぃな", "Nanami Tina"},
                { "佐伯由美香", "佐伯由美香", "さえきゆみか", "Saeki Yumika"},
                { "iori", "古川いおり", "こがわいおり", "Kogawa Iori"},
                { "加藤ツバキ", "加藤ツバキ", "かとうつばき", "Katou Tsubaki"},
                { "mizuho", "上原瑞穂", "うえはらみずほ", "Uehara Mizuho"},
                { "滝川菜々美", "滝川菜々美", "たきがわななみ", "Takigawa Nanami"},
                { "弥生みづき", "弥生みづき", "やよいみづき", "Yayoi Mizuki"},
                { "日野さやか", "日野さやか", "ひのさやか", "Hino Sayaka"},
                { "山手梨愛", "山手梨愛", "やまてりあ", "Yamate Ria"},
                { "八蜜凛", "八蜜凛", "はちみつりん", "Hachimitsu Rin"},
                { "kano", "香椎花乃", "かしいかの", "Kashii Kano"},
                { "京香栞", "京香栞", "きょうかしおり", "Kyoka Shiori"},
                { "yuzuki", "柚月ひまわり", "ゆづきひまわり", "Yuzuki Himawari"},
                { "ksrei", "黒島玲衣", "くろしまれい", "Kuroshima Rei"},
                { "naho", "小沢菜穂", "おざわ なほ", "Ozawa Naho"},
                { "nogi", "乃木絢愛", "のぎあやめ", "Nogi Ayame"},
                { "春明潤", "春明潤", "はるみじゅん", "Harumi Jun"},
                { "ths", "高橋しょう子", "たかはししょうこ", "Takahashi Shouko"},
                { "日下部加奈", "日下部加奈", "くさかべかな", "Kusakabe Kana"},
                { "東希美", "東希美", "あずまのぞみ", "Azuma Nozomi"},
                { "七瀬いおり", "七瀬いおり", "ななせいおり", "Nanase Iori"},
                { "加藤ツバキ", "加藤ツバキ", "かとうつばき", "Katou Tsubaki"},
                { "岬ひかり", "岬ひかり", "みさきひかり", "Misaki Hikari"},
                { "有賀みなほ", "有賀みなほ", "ありがみなほ", "Ariga Minaho"},        
                { "honoka", "米倉穂香", "よねくらほのか", "Yonekura Honoka"},
                { "momo", "桜空もも", "さくらもも", "Sakura Momo"},
                { "nami", "沖宮那美", "おきみやなみ", "Okimiya Nami"},
                { "yume", "西宮ゆめ", "にしみやゆめ", "Nishimiya Yume"},
                { "木村穂乃香", "木村穂乃香", "きむらほのか", "Kimura Honoka"},
                { "沖田杏梨", "沖田杏梨", "おきたあんり", "Okita Anri"},
                { "めぐり", "めぐり", "めぐり", "Meguri"},

                //系列
                { "gggg", "優優檔", "系列", "系列"},
                { "japcc", "日文字幕", "系列", "系列"},
                { "mmmm", "合集", "系列", "系列"},
                { "old", "古風", "系列", "系列"},
                { "dddd", "較差的待刪除", "系列", "系列"},
                { "rrrr", "有問題，待重抓", "系列", "系列"},
                { "ffff", "有問題，待重抓", "系列", "系列"},
                { "ssss", "可能有相同的", "系列", "系列"},
                { "wwww", "西洋的", "系列", "系列"},
                { "debut", "初登場", "系列", "系列"},
                { "nnnn", "無碼的", "系列", "系列"},
                { "kkkk", "韓國的", "系列", "系列"},
                { "cccc", "中國的", "系列", "系列"},
                { "xxxx", "?????", "系列", "系列"},
                { "rrrr", "待重抓", "系列", "系列"},
                { "rrrr", "待重抓", "系列", "系列"},
            };

            //------------------------------------------------------------  # 60個
        }

        private void richTextBox1_SelectionChanged(object sender, EventArgs e)
        {
            int index = richTextBox1.SelectionStart;

            // 目前是第幾行 (0開始)
            int line = richTextBox1.GetLineFromCharIndex(index);

            // 該行第一個字元的位置
            int firstChar = richTextBox1.GetFirstCharIndexFromLine(line);

            // 第幾欄
            int column = index - firstChar;

            //label1.Text = "列 " + (line + 1).ToString() + ", 行 " + (column + 1).ToString();
            //richTextBox2.Text += "列 " + (line + 1).ToString() + ", 行 " + (column + 1).ToString() + "\n";
        }

        private void Form1_FormClosing(object sender, FormClosingEventArgs e)
        {
            if (tb_foldername1.Text != "")
            {
                if (Directory.Exists(tb_foldername1.Text) == true)
                {
                    Properties.Settings.Default.search_path = tb_foldername1.Text;
                    Properties.Settings.Default.Save();
                }
            }

            get_filesize_limit();

            Properties.Settings.Default.flag_operation_mode = cb_operation_mode.Checked;  // 操作模式
            Properties.Settings.Default.filesize_min = size_limit_min;  // 搜尋 資料夾/檔案 的下限
            Properties.Settings.Default.filesize_max = size_limit_max;  // 搜尋 資料夾/檔案 的上限
            Properties.Settings.Default.flag_check_filesize_min = cb_limit_min.Checked;
            Properties.Settings.Default.flag_check_filesize_max = cb_limit_max.Checked;
            Properties.Settings.Default.flag_find_big_files = cb_search_big_files.Checked;  // 大
            Properties.Settings.Default.flag_find_small_files = cb_search_small_files.Checked;  // 小
            Properties.Settings.Default.flag_find_good_files = cb_search_good_files.Checked;  // 優
            Properties.Settings.Default.flag_find_same_files0 = cb_search_same_files0.Checked;  // 同
            Properties.Settings.Default.flag_find_same_files1 = cb_search_same_files1.Checked;  // 同
            Properties.Settings.Default.flag_find_same_files2 = cb_search_same_files2.Checked;  // 同
            Properties.Settings.Default.flag_find_same_files3 = cb_search_same_files3.Checked;  // 同
            Properties.Settings.Default.flag_search_folders_all = cb_search_folders_all.Checked;  // 全
            Properties.Settings.Default.flag_search_folders_empty = cb_search_folders_empty.Checked;  // 空
            Properties.Settings.Default.flag_search_folders_small = cb_search_folders_small.Checked;  // 小
            Properties.Settings.Default.tab_control_index = tab_control_index;
            if (listView_dir.Columns.Count > 0)
            {
                Properties.Settings.Default.lv_dir_cw0 = listView_dir.Columns[0].Width;
            }
            if (listView_file.Columns.Count > 0)
            {
                Properties.Settings.Default.lv_file_cw0 = listView_file.Columns[0].Width;
                Properties.Settings.Default.lv_file_cw1 = listView_file.Columns[1].Width;
                Properties.Settings.Default.lv_file_cw2 = listView_file.Columns[2].Width;
                Properties.Settings.Default.lv_file_cw3 = listView_file.Columns[3].Width;
            }
            if (listView_video.Columns.Count > 0)
            {
                Properties.Settings.Default.lv_video_cw0 = listView_video.Columns[0].Width;
                Properties.Settings.Default.lv_video_cw1 = listView_video.Columns[1].Width;
                Properties.Settings.Default.lv_video_cw2 = listView_video.Columns[2].Width;
                Properties.Settings.Default.lv_video_cw3 = listView_video.Columns[3].Width;
                Properties.Settings.Default.lv_video_cw4 = listView_video.Columns[4].Width;
                Properties.Settings.Default.lv_video_cw5 = listView_video.Columns[5].Width;
            }
            if (listView_rename_dir.Columns.Count > 0)
            {
                Properties.Settings.Default.lv_rename_dir_cw0 = listView_rename_dir.Columns[0].Width;
                Properties.Settings.Default.lv_rename_dir_cw1 = listView_rename_dir.Columns[1].Width;
            }
            if (listView_rename_file.Columns.Count > 0)
            {
                Properties.Settings.Default.lv_rename_file_cw0 = listView_rename_file.Columns[0].Width;
                Properties.Settings.Default.lv_rename_file_cw1 = listView_rename_file.Columns[1].Width;
            }

            //儲存搜尋路徑
            int len = listBox1.Items.Count;
            string save_path = string.Empty;
            for (int i = 0; i < len; i++)
            {
                save_path += listBox1.Items[i];
                if (i < (len - 1))
                    save_path += ";";
            }
            Properties.Settings.Default.search_foldernames = save_path;

            //儲存搜尋關鍵字
            len = listBox_search.Items.Count;
            save_path = string.Empty;
            for (int i = 0; i < len; i++)
            {
                save_path += listBox_search.Items[i];
                if (i < (len - 1))
                {
                    save_path += ";";
                }
            }
            Properties.Settings.Default.search_patterns = save_path;

            Properties.Settings.Default.Save();
        }

        void show_item_location()
        {
            //button
            int x_st = 10;
            int y_st = 10;
            int dx = 200 + 10;
            int dy = 60 + 10;

            groupBox_file.Size = new Size(220 - 40, 70 * 13 + 20);
            groupBox_file.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            groupBox_directory.Size = new Size(220 - 40, 70 * 13 + 20);
            groupBox_directory.Location = new Point(x_st + dx * 1 - 20, y_st + dy * 0);
            groupBox_disk.Size = new Size(220 - 40, 70 * 13 + 20);
            groupBox_disk.Location = new Point(x_st + dx * 2 - 40, y_st + dy * 0);
            y_st += 10;
            bt_file00.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_file01.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            bt_file02.Location = new Point(x_st + dx * 0, y_st + dy * 2);
            bt_file03.Location = new Point(x_st + dx * 0, y_st + dy * 3);
            bt_file04.Location = new Point(x_st + dx * 0, y_st + dy * 4);
            bt_file05.Location = new Point(x_st + dx * 0, y_st + dy * 5);
            bt_file06.Location = new Point(x_st + dx * 0, y_st + dy * 6);
            bt_file07.Location = new Point(x_st + dx * 0, y_st + dy * 7);
            bt_file08.Location = new Point(x_st + dx * 0, y_st + dy * 8);
            bt_file09.Location = new Point(x_st + dx * 0, y_st + dy * 9);
            bt_file10.Location = new Point(x_st + dx * 0, y_st + dy * 10);
            bt_file11.Location = new Point(x_st + dx * 0, y_st + dy * 11);
            bt_file12.Location = new Point(x_st + dx * 0, y_st + dy * 12);
            bt_dir00.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_dir01.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            bt_dir02.Location = new Point(x_st + dx * 0, y_st + dy * 2);
            bt_dir03.Location = new Point(x_st + dx * 0, y_st + dy * 3);
            bt_dir04.Location = new Point(x_st + dx * 0, y_st + dy * 4);
            bt_dir05.Location = new Point(x_st + dx * 0, y_st + dy * 5);
            bt_dir06.Location = new Point(x_st + dx * 0, y_st + dy * 6);
            bt_dir07.Location = new Point(x_st + dx * 0, y_st + dy * 7);
            bt_dir08.Location = new Point(x_st + dx * 0, y_st + dy * 8);
            bt_dir09.Location = new Point(x_st + dx * 0, y_st + dy * 9);
            bt_dir10.Location = new Point(x_st + dx * 0, y_st + dy * 10);
            bt_dir11.Location = new Point(x_st + dx * 0, y_st + dy * 11);
            bt_dir12.Location = new Point(x_st + dx * 0, y_st + dy * 12);
            bt_disk00.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_disk01.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            bt_disk02.Location = new Point(x_st + dx * 0, y_st + dy * 2);
            bt_disk03.Location = new Point(x_st + dx * 0, y_st + dy * 3);
            bt_disk04.Location = new Point(x_st + dx * 0, y_st + dy * 4);
            bt_disk05.Location = new Point(x_st + dx * 0, y_st + dy * 5);
            bt_disk06.Location = new Point(x_st + dx * 0, y_st + dy * 6);
            bt_disk07.Location = new Point(x_st + dx * 0, y_st + dy * 7);
            bt_disk08.Location = new Point(x_st + dx * 0, y_st + dy * 8);
            bt_disk09.Location = new Point(x_st + dx * 0, y_st + dy * 9);
            bt_disk10.Location = new Point(x_st + dx * 0, y_st + dy * 10);
            bt_disk11.Location = new Point(x_st + dx * 0, y_st + dy * 11);
            bt_disk12.Location = new Point(x_st + dx * 0, y_st + dy * 12);

            x_st += 40;
            y_st = 10;
            int W = 1240 + 180 + 8 - 160;
            groupBox1.Size = new Size(W, 106 + 50);
            groupBox1.Location = new Point(x_st + dx * 3 - 100, y_st + dy * 0 - 14);

            int dd = 110;
            listView_dir.Size = new Size(W, 500);
            listView_dir.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 1 + 24 + 50);
            listView_file.Size = new Size(W, 500);
            listView_file.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 1 + 24 + 50);
            listView_video.Size = new Size(W, 500);
            listView_video.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 1 + 24 + 50);
            listView_rename_dir.Size = new Size(W, 500);
            listView_rename_dir.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 1 + 24 + 50);
            listView_rename_file.Size = new Size(W, 500);
            listView_rename_file.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 1 + 24 + 50);
            pictureBox1.Location = new Point(x_st + dx * 2 + dd + W - 195, y_st + dy * 1 + 24 + 50);

            bt_clear2.Location = new Point(listView_dir.Location.X + listView_dir.Size.Width - bt_clear2.Size.Width, listView_dir.Location.Y + listView_dir.Size.Height - bt_clear2.Size.Height);
            bt_clear2.BringToFront();

            richTextBox1.Size = new Size(W, 280);
            richTextBox1.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 5 + 24 + 200 + 74);

            bt_clear.Location = new Point(richTextBox1.Location.X + richTextBox1.Size.Width - bt_clear.Size.Width, richTextBox1.Location.Y + richTextBox1.Size.Height - bt_clear.Size.Height);
            bt_copy_rtb_data.Location = new Point(richTextBox1.Location.X + richTextBox1.Width - bt_copy_rtb_data.Width, richTextBox1.Location.Y + richTextBox1.Height - bt_clear.Height - bt_copy_rtb_data.Height);

            show_item_location_common();
        }

        void show_item_location_my_file_manager()
        {
            groupBox_file.Visible = false;
            groupBox_directory.Visible = false;
            groupBox_disk.Visible = false;

            //button
            int x_st = 10;
            int y_st = 10;
            int dx = 200 + 10;
            int dy = 60 + 10;

            int W = 1500;
            groupBox1.Size = new Size(W - 120, 106 + 50);
            groupBox1.Location = new Point(x_st + dx * 0, y_st + dy * 0 - 16);

            listView_dir.Size = new Size(W, 360);
            listView_dir.Location = new Point(x_st + dx * 0, y_st + dy * 1 + 24 + 50);
            listView_file.Size = new Size(W, 360);
            listView_file.Location = new Point(x_st + dx * 0, y_st + dy * 1 + 24 + 50);
            listView_video.Size = new Size(W, 360);
            listView_video.Location = new Point(x_st + dx * 0, y_st + dy * 1 + 24 + 50);
            listView_rename_dir.Size = new Size(W, 360);
            listView_rename_dir.Location = new Point(x_st + dx * 0, y_st + dy * 1 + 24 + 50);
            listView_rename_file.Size = new Size(W, 360);
            listView_rename_file.Location = new Point(x_st + dx * 0, y_st + dy * 1 + 24 + 50);
            pictureBox1.Location = new Point(x_st + dx * 0 + W - 195, y_st + dy * 1 + 24 + 50);

            bt_clear2.Location = new Point(listView_dir.Location.X + listView_dir.Size.Width - bt_clear2.Size.Width, listView_dir.Location.Y + listView_dir.Size.Height - bt_clear2.Size.Height);
            bt_clear2.BringToFront();

            richTextBox1.Size = new Size(W, 360);
            richTextBox1.Location = new Point(x_st + dx * 0, y_st + dy * 5 + 24 + 134);
            bt_clear.Location = new Point(richTextBox1.Location.X + richTextBox1.Size.Width - bt_clear.Size.Width, richTextBox1.Location.Y + richTextBox1.Size.Height - bt_clear.Size.Height);
            bt_copy_rtb_data.Location = new Point(richTextBox1.Location.X + richTextBox1.Width - bt_copy_rtb_data.Width, richTextBox1.Location.Y + richTextBox1.Height - bt_clear.Height - bt_copy_rtb_data.Height);

            show_item_location_common();
        }

        void show_item_location_common()
        {
            int w = 200;
            int x_st = 3;
            int y_st = 10;
            int dx = w + 10;
            int dy = w + 10;

            richTextBox2.Visible = false;

            // 分頁部分
            tabControl1.Size = new Size(480, 140);
            tabControl1.Location = new Point(x_st, y_st);

            //搜尋資料夾
            groupBox_search.Size = new Size(w + 110, 140);
            groupBox_search.Location = new Point(x_st + 490, y_st);
            bt_open_dir1.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            tb_foldername1.Size = new Size(w + 30, 100);
            tb_foldername1.Location = new Point(x_st + dx * 0 + 50, y_st + dy * 0);
            int ddy = 32;
            tb_search.Size = new Size(w - 5, 100);
            tb_search.Location = new Point(x_st + dx * 0 + 50, y_st + dy * 0 + ddy * 1);
            tb_foldername.Size = new Size(w + 80 + 15, 100);
            tb_foldername.Location = new Point(x_st + dx * 0, y_st + dy * 0 + ddy * 2);
            tb_filename.Size = new Size(w + 80 + 15, 100);
            tb_filename.Location = new Point(x_st + dx * 0, y_st + dy * 0 + ddy * 3);
            cb_search_pattern.Location = new Point(x_st + dx * 2 - 122 - 50, y_st + dy * 0 + ddy * 1 + 12);
            cb_search_pattern.Text = "搜尋";
            cb_search_this_folder.Location = new Point(x_st + dx * 2 - 86 - 50, y_st + dy * 0 + 12);
            cb_search_this_folder.Text = "";

            //搜尋資料夾
            groupBox_folder.Size = new Size(w + 50, 140);
            groupBox_folder.Location = new Point(x_st + 810, y_st);
            listBox1.Size = new Size(w + 0, 120);
            listBox1.Location = new Point(10, 16);
            bt_add.Location = new Point(10 + 210, 16);
            bt_remove.Location = new Point(10 + 210, 16 + 40);
            bt_remove_all.Location = new Point(10 + 210, 16 + 80);

            //------------------------------------------------------------  # 60個

            //其他放外面的
            x_st = 1080;
            y_st = 10;
            dx = 45 + 5;
            dy = 45 + 5;

            lb_search_result1.Location = new Point(x_st + dx * 1 - 110, y_st + dy * 0 + 10);
            lb_search_result2.Location = new Point(x_st + dx * 1 - 110, y_st + dy * 0 + 34);
            lb_search_result1.Text = "";
            lb_search_result2.Text = "";

            //------------------------------------------------------------  # 60個

            //分頁內的設定
            x_st = 10;
            y_st = 10;
            dx = 45 + 5;
            dy = 45 + 5;
            //那些小icon 第0頁 資料夾
            bt_export_foldername.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            //那些小icon 第1頁 檔案
            bt_export_filename.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_export_doc.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            //那些小icon 第2頁 影片
            bt_export_video.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_start_files.Location = new Point(x_st + dx * 1, y_st + dy * 0);
            bt_start_all_files.Location = new Point(x_st + dx * 2, y_st + dy * 0);
            bt_start_files_good.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            bt_auto_rename.Location = new Point(x_st + dx * 1, y_st + dy * 1);

            cb_auto_rename.Location = new Point(x_st + dx * 2, y_st + dy * 1 - 6);
            cb_auto_rename.Text = "改";
            cb_rename_folder.Location = new Point(x_st + dx * 2, y_st + dy * 1 + 15 - 6);
            cb_rename_folder.Text = "資";
            cb_show_all.Location = new Point(x_st + dx * 2, y_st + dy * 1 + 30 - 6);
            cb_show_all.Text = "全";
            cb_save_info.Location = new Point(x_st + dx * 2, y_st + dy * 1 + 46 - 6);
            cb_save_info.Text = "存";
            //那些小icon 第3頁 搜尋
            bt_search_pattern_vcs.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_search_pattern_python.Location = new Point(x_st + dx * 1, y_st + dy * 0);
            bt_open_with_vcs_python.Location = new Point(x_st + dx * 2, y_st + dy * 0);
            bt_open_with_ue.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            bt_winmerge.Location = new Point(x_st + dx * 1, y_st + dy * 1);
            bt_replace.Location = new Point(x_st + dx * 2, y_st + dy * 1);
            //那些小icon 第4頁 磁碟
            label1.Location = new Point(x_st + dx * 0, y_st + dy * 0 + 10);
            comboBox_drive.Location = new Point(x_st + dx * 0 + 65, y_st + dy * 0 + 4);
            bt_show_disk_info.Location = new Point(x_st + dx * 0 + 65, y_st + dy * 0 + 50);
            pictureBox1.Size = new Size(220 - 25, 270 - 15);
            pictureBox1.Visible = false;
            //那些小icon 第5頁 檔名檢查
            bt_open_text_file.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_compare_text.Location = new Point(x_st + dx * 1, y_st + dy * 0);
            bt_compare_text_info.Location = new Point(x_st + dx * 2, y_st + dy * 0);
            lb_compare_text1.Location = new Point(x_st + dx * 5, y_st + dy * 0);
            lb_compare_text2.Location = new Point(x_st + dx * 5, y_st + dy * 0 + 30);
            lb_compare_text1.Text = "";
            lb_compare_text2.Text = "";
            //那些小icon 第6頁 其他
            bt_test0.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            bt_test1.Location = new Point(x_st + dx * 1, y_st + dy * 0);
            bt_test2.Location = new Point(x_st + dx * 2, y_st + dy * 0);
            bt_test3.Location = new Point(x_st + dx * 3, y_st + dy * 0);
            bt_test4.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            bt_test5.Location = new Point(x_st + dx * 1, y_st + dy * 1);
            bt_test6.Location = new Point(x_st + dx * 2, y_st + dy * 1);
            bt_test7.Location = new Point(x_st + dx * 3, y_st + dy * 1);
            bt_setup.Location = new Point(x_st + dx * 8, y_st + dy * 0);
            cb_operation_mode.Location = new Point(x_st + dx * 8, y_st + dy * 1 + 30);
            cb_operation_mode.Text = "簡易";

            //第0頁 資料夾 全空小
            cb_search_folders_all.Location = new Point(x_st + dx * 1, y_st + dy * 0);
            cb_search_folders_empty.Location = new Point(x_st + dx * 1, y_st + dy * 0 + 30);
            cb_search_folders_small.Location = new Point(x_st + dx * 1, y_st + dy * 0 + 60);

            //第1頁 檔案 搜尋條件
            x_st = 8;
            y_st = 10;
            int yy = 20;
            //搜尋大檔, 下限
            cb_limit_min.Location = new Point(x_st + dx * 1, y_st + yy * 0);
            tb_limit_min.Size = new Size(50, 100);
            tb_limit_min.Location = new Point(x_st + dx * 1 + 115, y_st + dy * 0 - 10 + 2);
            //搜尋小檔, 上限
            cb_limit_max.Location = new Point(x_st + dx * 1, y_st + yy * 1);
            tb_limit_max.Size = new Size(50, 100);
            tb_limit_max.Location = new Point(x_st + dx * 1 + 115, y_st + dy * 0 + 18 + 2);

            bt_delete_file.Location = new Point(x_st + dx * 7, y_st + dy * 0);
            bt_open_folder.Location = new Point(x_st + dx * 8, y_st + dy * 0);

            //影片 大小優
            cb_search_big_files.Location = new Point(x_st + dx * 3, y_st + 50);  // 大
            cb_search_small_files.Location = new Point(x_st + dx * 3, y_st + 50 + 18);  // 小
            cb_search_good_files.Location = new Point(x_st + dx * 3, y_st + 50 + 36);  // 優

            //第2頁 影片 比較
            groupBox_compare.Size = new Size(210, 56);
            groupBox_compare.Location = new Point(x_st + dx * 5, y_st + dy * 1);  // 比較

            yy = 17;
            cb_search_same_files0.Location = new Point(x_st + dx * 0, y_st + 6);  // 同
            cb_search_same_files1.Location = new Point(x_st + dx * 0, y_st + 26);  // 同
            cb_search_same_files2.Location = new Point(x_st + dx * 1 + 24, y_st + 6);  // 同
            cb_search_same_files3.Location = new Point(x_st + dx * 1 + 24, y_st + 26);  // 同
            cb_search_same_files0.Text = "完整檔名";
            cb_search_same_files1.Text = "模糊檔名";
            cb_search_same_files2.Text = "完整容量";
            cb_search_same_files3.Text = "模糊容量";
            bt_compare.Size = new Size(45, 40);
            bt_compare.Location = new Point(x_st + dx * 3, y_st + 2);

            //第3頁 尋關鍵字
            x_st = 8;
            y_st = 10;

            tb_search_pattern.Size = new Size(150, 30);
            tb_search_pattern.Location = new Point(x_st + dx * 3, y_st + dy * 0);
            listBox_search.Size = new Size(150, 79);
            listBox_search.Location = new Point(x_st + dx * 3, y_st + dy * 0 + 36);
            cb_search_option1.Text = "30";
            cb_search_option1.Location = new Point(x_st + dx * 6 + 4, y_st + dy * 0);
            bt_remove2.Location = new Point(x_st + dx * 6 + 4, y_st + dy * 0 + 45);
            bt_remove_all2.Location = new Point(x_st + dx * 6 + 4, y_st + dy * 0 + 70);

            bt_export_foldername.BackColor = Color.Pink;
            bt_export_filename.BackColor = Color.Pink;
            bt_export_video.BackColor = Color.Pink;

            //針對某控件的邊緣 設定表單大小
            this.ClientSize = new Size(richTextBox1.Right + 10, richTextBox1.Bottom + 10);

            this.Text = "vcs_DiskDirectoryFile1";

            //設定執行後的表單起始位置, 正中央
            this.StartPosition = FormStartPosition.Manual;
            this.Location = new Point((Screen.PrimaryScreen.Bounds.Width - this.Size.Width) / 2, (Screen.PrimaryScreen.Bounds.Height - this.Size.Height) / 2);
        }

        private void bt_clear_Click(object sender, EventArgs e)
        {
            richTextBox1.Clear();
        }

        private void bt_clear2_Click(object sender, EventArgs e)
        {
            listView_dir.Clear();
            listView_file.Clear();
            listView_video.Clear();
            listView_rename_dir.Clear();
            listView_rename_file.Clear();

            fileinfos.Clear();
            folderinfos.Clear();  // TBD
            lb_search_result1.Text = "";
            lb_search_result2.Text = "";
        }

        void show_item_location_listview()
        {
            if (flag_export_dir == true)  // 找資料夾, 全/空/小
            {
                listView_dir.Visible = true;
                listView_file.Visible = false;
                listView_video.Visible = false;
                listView_rename_dir.Visible = false;
                listView_rename_file.Visible = false;
            }
            else if ((flag_export_file == true) || (flag_export_katfile == true) || (flag_search_text_mode == true))  // 匯出檔名 或 Katfile 或 搜尋文字模式
            {
                listView_dir.Visible = false;
                listView_file.Visible = true;
                listView_video.Visible = false;
                listView_rename_dir.Visible = false;
                listView_rename_file.Visible = false;
            }
            else if (flag_auto_rename_file_mode == true)  // 自動修正檔名模式
            {
                listView_dir.Visible = false;
                listView_file.Visible = false;
                listView_video.Visible = false;
                listView_rename_dir.Visible = false;
                listView_rename_file.Visible = true;
            }
            else if (flag_auto_rename_dir_mode == true)  // 自動修正資料夾名模式
            {
                listView_dir.Visible = false;
                listView_file.Visible = false;
                listView_video.Visible = false;
                listView_rename_dir.Visible = true;
                listView_rename_file.Visible = false;
            }
            else if (flag_export_video == true)  // 找影片檔
            {
                listView_dir.Visible = false;
                listView_file.Visible = false;
                listView_video.Visible = true;
                listView_rename_dir.Visible = false;
                listView_rename_file.Visible = false;
            }
            else
            {
                listView_dir.Visible = false;
                listView_file.Visible = false;
                listView_video.Visible = false;
                listView_rename_dir.Visible = false;
                listView_rename_file.Visible = false;
            }
        }

        //------------------------------------------------------------  # 60個

        void show_filenames(FileInfo[] fis)
        {
            int len = fis.Length;
            richTextBox1.Text += "共有 " + len.ToString() + " 個檔案\n";

            for (int i = 0; i < len; i++)
            {
                richTextBox1.Text += fis[i].Name + "\n";
            }
        }

        void show_filenames(string[] filenames)
        {
            int len = filenames.Length;
            richTextBox1.Text += "共有 " + len.ToString() + " 個檔案\n";

            for (int i = 0; i < len; i++)
            {
                richTextBox1.Text += filenames[i] + "\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void DeleteDirectory(string foldername)
        {
            // 找資料夾, 一層
            string[] dirs = Directory.GetDirectories(foldername);  // 取得指定目錄中子目錄的名稱, 一層
            Array.Sort(dirs);  // 排序
            foreach (string dir in dirs)
            {
                richTextBox1.Text += "刪除子目錄 : " + dir + "\n";
                DeleteDirectory(dir);
            }

            // 找檔案, 一層
            string[] filenames = Directory.GetFiles(foldername);  // 取得指定目錄中檔案的名稱
            foreach (string filename in filenames)
            {
                richTextBox1.Text += "刪除檔案 : " + filename + "\n";
                File.SetAttributes(filename, FileAttributes.Normal);
                File.Delete(filename);  // 刪除檔案
            }
            Directory.Delete(foldername, false);  // 非遞迴
        }

        //刪除資料夾，recursive為True時，直接刪除資料夾及其資料夾下所有文件或資料夾;recursive為False時，需先將資料夾下所有文件或資料夾刪除
        private void DeleteDirectory(string foldername, bool recursive)
        {
            if (recursive)
            {
                Directory.Delete(foldername, true);  // 遞迴
                richTextBox1.Text += "已刪除資料夾: " + foldername + "\n";
            }
            else
            {
                richTextBox1.Text += "需要先把資料夾內的檔案刪除\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_file00_Click(object sender, EventArgs e)
        {
            /*
            //File 的方法
            File.Exists()
            File.Create()
            File.Copy()  // 檔案拷貝
            File.Move()  // 檔案重新命名
            File.Delete()  // 刪除檔案
            File.Open()
            File.OpenRead()
            //讀寫類
            File.ReadAllLines()  // 將純文字檔拆成一行一行的字串陣列
            File.ReadAllText()  // 將檔案讀取為字串
            File.WriteAllText()
            File.AppendAllText()  // 把字串附加到檔案尾端
            //取得檔案時間
            File.GetCreationTime()	檔案建立時間
            File.GetLastWriteTime()	檔案最後修改時間 或 資料夾最後修改時間
            File.GetLastAccessTime()檔案最後存取時間
            //設定檔案時間
            File.SetCreationTime()
            File.SetLastWriteTime()
            File.SetLastAccessTime()

            File.GetAttributes()  取得檔案屬性
            File.SetAttributes()  設定檔案屬性
            */

            //檢查檔案 新建檔案 複製檔案

            richTextBox1.Text += "檔案1 拷貝 到 檔案2\n";

            string filename1 = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
            string filename2 = @"D:\_git\vcs\_1.data\______test_files1\picture1a.jpg";

            if (File.Exists(filename1) == true)  // 確認檔案1是否存在
            {
                richTextBox1.Text += "檔案1存在, 準備複製\n";
                if (File.Exists(filename2) == false)  // 確認檔案2是否存在
                {
                    File.Copy(filename1, filename2);  // 檔案拷貝
                    richTextBox1.Text += "已複製檔案, 檔案1 拷貝 到 檔案2\n";
                }
                else
                {
                    richTextBox1.Text += "檔案2已存在，無法複製\n";

                    string filename3 = @"D:\_git\vcs\_1.data\______test_files1\picture1ccc.jpg";
                    //移動檔案，從 filename2 移動到 filename3
                    if (File.Exists(filename3) == false)  // 確認檔案3是否存在
                    {
                        File.Move(filename2, filename3);  // 檔案重新命名
                        richTextBox1.Text += "已移動檔案: " + filename2 + " 到 " + filename3 + "\n";
                    }
                    else
                    {
                        richTextBox1.Text += "檔案: " + filename3 + " 已存在，無法移動\n";

                        File.Delete(filename3);  // 刪除檔案
                        richTextBox1.Text += "檔案3已存在, 已刪除\n";
                    }
                }
            }
            else
            {
                richTextBox1.Text += "檔案1不存在，無法複製\n";

                // 偽執行 File.Create(filename1);
                richTextBox1.Text += "檔案1不存在, 已建立\n";
            }

            //------------------------------------------------------------  # 60個

            //建立檔案
            string filename4 = @"D:\_git\vcs\_1.data\______test_files1\picture1a.jpg";
            FileStream fs = File.Create(filename4);
            fs.Close();
            richTextBox1.Text += "已建立檔案: " + filename4 + "\n";

            //------------------------------------------------------------  # 60個

            richTextBox1.Text += "各種 Directory/File 操作\n";

            string filename1b = @"D:\_git\vcs\_1.data\______test_files1\__RW\_txt\article.txt";
            string filename2b = @"D:\_git\vcs\_1.data\______test_files1\tmp_article.txt";
            string filename3b = @"D:\_git\vcs\_1.data\______test_files1\tmp_article_new.txt";

            if (File.Exists(filename1b) == false)
            {
                richTextBox1.Text += "檔案不存在, 建立之。\n";
            }

            if (File.Exists(filename2b) == false)
            {
                richTextBox1.Text += "檔案 : " + filename2b + ", 不存在, 建立之\n";
                File.Copy(filename1b, filename2b);  // 檔案拷貝
            }

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            if (File.Exists(filename3b) == true)
            {
                richTextBox1.Text += "檔案 : " + filename3b + ", 已存在, 刪除之\n";
                richTextBox1.Text += "直接刪除, 不放進垃圾桶\n";
                File.Delete(filename3b);  // 刪除檔案
            }

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //複製檔案
            string new_filename = "aaaaa.cs";
            if (File.Exists(new_filename) == true)
            {
                richTextBox1.Text += "檔案已存在, 無法複製檔案\n";
            }
            else
            {
                File.Copy(@"../../Form1.cs", new_filename);  // 檔案拷貝
                richTextBox1.Text += "複製檔案完成\n";
            }

            //------------------------------------------------------------  # 60個

            //檔案已存在的FileCopy/Move

            string filename_source = @"D:\_git\vcs\_1.data\______test_files1\bear.jpg";
            string filename_destination = @"D:\_git\vcs\_1.data\______test_files1\_cpfile\ccc.jpg";   //要寫完整檔名

            richTextBox1.Text += "檔案已存在的FileCopy/Move\n";
            try
            {
                //File.Copy(filename_source, filename_destination);  // 檔案拷貝     //若檔案已存在, 會出現IOException
                //File.Move(filename_source, filename_destination);  // 檔案重新命名     //若檔案已存在, 會出現IOException
                File.Copy(filename_source, filename_destination, true); //檔案拷貝, true : 覆蓋檔案
                //File.Move(filename_source, filename_destination, true);  // 檔案重新命名 //true : 覆蓋檔案
            }
            catch (Exception ex)
            {
                richTextBox1.Text += "錯誤訊息m : " + ex.Message + "\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_file01_Click(object sender, EventArgs e)
        {
            //FileInfo 的方法

            //取得檔案資訊 FileInfo

            filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__RW\_txt\article.txt";

            get_FileInfo(filename);
        }

        //------------------------------------------------------------  # 60個

        private void bt_file02_Click(object sender, EventArgs e)
        {
            //File 屬性相關

            // 屬性相關 GetAttributes SetAttributes

            // 刪除檔案前，先設定檔案屬性為[正常的]
            // File.SetAttributes(filename, FileAttributes.Normal);

            filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";

            FileInfo fi = new FileInfo(filename);
            FileAttributes attr = fi.Attributes;

            if ((attr & FileAttributes.ReadOnly) > 0)
            {
                richTextBox1.Text += "唯讀檔案\n";
            }
            else
            {
                richTextBox1.Text += "一般檔案\n";
            }

            richTextBox1.Text += "------------------------------\n";  // 30個

            /*
            FileAttributes attr = (new FileInfo(filename)).Attributes;
            Console.Write("UnAuthorizedAccessException: Unable to access file. ");
            if ((attr & FileAttributes.ReadOnly) > 0)
                Console.Write("The file is read-only.");
            */

            richTextBox1.Text += "------------------------------\n";  // 30個

            //設定檔案屬性
            filename = @"D:\_git\vcs\_1.data\______test_files1\__pic\_anime\_貓咪\cat1.png";

            fi = new FileInfo(filename);
            fi.Attributes = FileAttributes.ReadOnly;  // 唯讀
            fi.Attributes = FileAttributes.System;  // 系統
            fi.Attributes = FileAttributes.Archive;  // 存檔
            fi.Attributes = FileAttributes.Hidden;  // 隱藏

            //------------------------------------------------------------  # 60個

            richTextBox1.Text += "檔案屬性 : " + File.GetAttributes(filename).ToString() + "\n";

            richTextBox1.Text += File.GetAttributes(filename) + "\n";
            File.SetAttributes(filename, FileAttributes.ReadOnly);
            //File.SetAttributes(filename, FileAttributes.Hidden);//隱藏
            richTextBox1.Text += File.GetAttributes(filename) + "\n";

            if ((File.GetAttributes(filename) & FileAttributes.ReadOnly) == FileAttributes.ReadOnly)
            {
                richTextBox1.Text += "檔案唯讀，不能修改檔案時間\n";
            }
            else
            {
                richTextBox1.Text += "修改檔案時間\n";
                File.SetAttributes(filename, FileAttributes.Archive);
                File.SetAttributes(filename, FileAttributes.Archive | FileAttributes.Hidden);
                File.SetAttributes(filename, FileAttributes.Archive | FileAttributes.Hidden | FileAttributes.ReadOnly);
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_file03_Click(object sender, EventArgs e)
        {
            /*
            //File的檔案操作方法
            File.Create()
            File.Copy()  // 檔案拷貝
            File.Move()  // 檔案重新命名
            File.Delete()  // 刪除檔案
            */

            //根據時間建立臨時檔案
            string filename = "tmp_" + DateTime.Now.ToString("yyyyMMddhhmmss") + ".txt";
            File.Create(filename);//創建文件
            richTextBox1.Text += "已建立新檔案 : " + filename + "\n";

            /* NG
            string new_filename = "_tmp_new_filename22222.txt";
            FileInfo fi = new FileInfo(filename);
            fi.MoveTo(new_filename);
            richTextBox1.Text += "已重新命名檔案 : " + new_filename + "\n";
            */

            //刪除檔案 (不使用資源回收筒)
            filename = @"D:\_git\vcs\_1.data\______test_files1\vcs_test.txt";
            FileInfo fi = new FileInfo(filename);
            if (fi.Exists == true)  // 確認檔案是否存在
            {
                fi.Delete();  // 刪除檔案
                richTextBox1.Text += "檔案刪除成功\n";
            }
            else
            {
                richTextBox1.Text += "找不到檔案\n";
            }

            //------------------------------------------------------------  # 60個

            //刪除檔案 (使用資源回收筒)

            //先將Microsoft.VisualBasic.Dll加入參考。
            //參考/加入參考/.NET/Microsoft.VisualBasic
            //加上 using Microsoft.VisualBasic.FileIO;    //引用Microsoft.VisualBasic.FileIO命名空間。

            string delete_filename = @"C:\Users\070601\Desktop\zzzzzzz.jpg";

            if (File.Exists(delete_filename) == true)
            {
                FileSystem.DeleteFile(delete_filename, UIOption.OnlyErrorDialogs, RecycleOption.SendToRecycleBin);
                richTextBox1.Text += "已將檔案 : " + delete_filename + " 移至資源回收筒\n";
            }
            else
            {
                richTextBox1.Text += "檔案 : " + delete_filename + " 不存在\n";
            }
        }

        //------------------------------------------------------------  # 60個

        void show_file_info(string filename)
        {
            richTextBox1.Text += "檔案 : " + filename + "\n";
            richTextBox1.Text += "檔案建立時間 : " + File.GetCreationTime(filename) + "\n";
            richTextBox1.Text += "檔案最後修改時間 : " + File.GetLastWriteTime(filename) + "\n";
            richTextBox1.Text += "檔案最後存取時間 : " + File.GetLastAccessTime(filename) + "\n";
            richTextBox1.Text += "檔案屬性 : " + File.GetAttributes(filename).ToString() + "\n";
        }

        private void bt_file04_Click(object sender, EventArgs e)
        {
            //File的 Get / Set 方法

            // File.Get

            string filename = @"D:\_git\vcs\_1.data\______test_files1\bear.jpg";

            filename = @"D:\_git\vcs\_1.data\______test_files1\article.txt";

            show_file_info(filename);

            richTextBox1.Text += "\n改變檔案時間 與 檔案屬性\n\n";

            File.SetCreationTime(filename, new DateTime(1985, 5, 4));
            File.SetLastWriteTime(filename, new DateTime(1995, 6, 5));
            File.SetLastAccessTime(filename, new DateTime(2005, 7, 6));
            //File.SetLastAccessTime(filename, DateTime.Now);  // touch
            //File.SetLastWriteTime(filename, DateTime.Now);  // touch

            show_file_info(filename);

            //------------------------------------------------------------  # 60個

            //讀取設定檔案時間
            filename = @"D:\_git\vcs\_1.data\______test_files1\mega.txt";

            show_file_info(filename);

            //一段時間以後的寫法
            DateTime dt_new1 = File.GetCreationTime(filename) + new TimeSpan(1, 13, 42, 59);    //現在時間 + 1天13時42分59秒
            DateTime dt_new2 = File.GetLastWriteTime(filename) + new TimeSpan(1, 13, 42, 59);    //現在時間 + 1天13時42分59秒
            DateTime dt_new3 = File.GetLastAccessTime(filename) + new TimeSpan(1, 13, 42, 59);    //現在時間 + 1天13時42分59秒

            File.SetCreationTime(filename, dt_new1);
            File.SetLastWriteTime(filename, dt_new2);
            File.SetLastAccessTime(filename, dt_new3);
            richTextBox1.Text += "檔案: " + filename + "\t設定讀寫時間\n";
            richTextBox1.Text += "SetCreationTime\t" + dt_new1 + "\n";
            richTextBox1.Text += "SetLastWriteTime\t" + dt_new2 + "\n";
            richTextBox1.Text += "SetLastAccessTime\t" + dt_new3 + "\n";

            //------------------------------------------------------------  # 60個

            filename = @"D:\_git\vcs\_1.data\______test_files1\mega.txt";
            show_file_info(filename);
        }

        //------------------------------------------------------------  # 60個

        private void bt_file05_Click(object sender, EventArgs e)
        {
            //建立刪除檔案資料夾

            //建立一個新資料夾
            string new_foldername = @"D:/_git/vcs/_1.data/______test_files_file_name2/aaaa/bbbb";

            if (Directory.Exists(new_foldername) == false)  // 確認資料夾是否存在
            {
                // 新增資料夾
                Directory.CreateDirectory(new_foldername);  // 新增資料夾
                richTextBox1.Text += "新增資料夾 : " + new_foldername + "\n";
            }
            else
            {
                richTextBox1.Text += "資料夾: " + new_foldername + " 已存在, 無法重新建立\n";
            }

            //------------------------------------------------------------  # 60個

            //刪除資料夾
            string delete_foldername = @"D:/_git/vcs/_1.data/______test_files_file_name2";

            /*
            // 僅能刪除空資料夾, 沒有 true/false
            if (Directory.Exists(delete_foldername) == false)  // 確認資料夾是否存在
            {
                richTextBox1.Text += "資料夾: " + delete_foldername + " 不存在，不能刪除\n";
            }
            else
            {
                Directory.Delete(delete_foldername);  // 僅能刪除空資料夾
                richTextBox1.Text += "已刪除資料夾: " + delete_foldername + "\n";
            }
            */

            /*
            if (Directory.Exists(delete_foldername) == true)  // 確認資料夾是否存在
            {
                try
                {
                    //若有多層要用 true
                    Directory.Delete(delete_foldername, true);  // 遞迴
                    //Directory.Delete(delete_foldername, false);  // 非遞迴
                    richTextBox1.Text += "已刪除資料夾" + delete_foldername + "\n";
                }
                catch
                {
                    richTextBox1.Text += "無法刪除資料夾" + delete_foldername + "\n";
                }
            }
            else
            {
                richTextBox1.Text += "資料夾: " + delete_foldername + " 不存在，不能刪除\n";
            }
            */

            //------------------------------------------------------------  # 60個

            //刪除資料夾, 多層一一刪除檔案再刪除資料夾
            delete_foldername = @"D:/_git/vcs/_1.data/______test_files_file_name2";

            if (Directory.Exists(delete_foldername) == true)  // 確認資料夾是否存在
            {
                richTextBox1.Text += "刪除資料夾: " + delete_foldername + "\n";
                try
                {
                    DeleteDirectory(delete_foldername);
                    //Directory.Delete(delete_foldername, true);   //recurrsive
                    //Directory.Delete(delete_foldername, false);   //not recurrsive
                    richTextBox1.Text += "OK\n";
                }
                catch
                {
                    richTextBox1.Text += "FAIL\n";
                }
            }
            else
            {
                richTextBox1.Text += "資料夾: " + delete_foldername + " 不存在，不能刪除\n";
            }


            return;

            //Directory.Delete 刪除資料夾

            string destDirName1 = @"D:\_git\vcs\_1.data\______test_files1\folder2";
            string destDirName2 = @"D:\_git\vcs\_1.data\______test_files1\folder22";
            DeleteDirectory(destDirName1, true);
            DeleteDirectory(destDirName2, true);

            //------------------------------------------------------------  # 60個

            //Directory.Delete 目錄不是空的

            delete_foldername = @"D:\_git\vcs\_1.data\______test_files1\_cpfile";

            richTextBox1.Text += "Directory.Delete 目錄不是空的\n";
            try
            {
                //Directory.Delete(delete_foldername); //若目錄不是空的, 會出現IOException
                Directory.Delete(delete_foldername, true);  // 遞迴, 強制刪除不是空的目錄
            }
            catch (Exception ex)
            {
                richTextBox1.Text += "錯誤訊息m : " + ex.Message + "\n";
            }

            //------------------------------------------------------------  # 60個

            //刪除資料夾下子資料夾(偽)

            delete_foldername = @"D:/_git/vcs/_1.data/______test_files1";
            DateTime dt = DateTime.Now;

            DirectoryInfo dinfo = new DirectoryInfo(delete_foldername);

            // 找資料夾, 一層
            DirectoryInfo[] dis = dinfo.GetDirectories();  // 傳回目前目錄的子目錄, 一層
            foreach (DirectoryInfo di in dis)
            {
                //建立時間
                if (di.CreationTime < Convert.ToDateTime(dt.AddDays(-(dt.Day) + 1)))
                {
                    //di.Delete();
                    richTextBox1.Text += "path = " + di + "\n";
                }
            }

            /*
            //File.Create()

            // 偽執行 File.Create(filename1);
            richTextBox1.Text += "檔案1不存在, 已建立\n";

            */

            //新增檔案
            string filename = "tmp_new_file.txt";
            if (File.Exists(filename) == true)
            {
                richTextBox1.Text += "檔案已存在, 無法重新建立\n";
            }
            else
            {
                StreamWriter sw = File.CreateText(filename);
                richTextBox1.Text += "新增檔案 完成\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_file06_Click(object sender, EventArgs e)
        {
            // 搜尋檔案-檔名
            richTextBox1.Text += "搜尋檔案, 只找一層 IMG_20180228_215525.jpg\n";

            string foldername = @"D:\_git\vcs\_1.data\______test_files1\__pic\_icon";
            DirectoryInfo di = new DirectoryInfo(foldername);

            // 搜尋完整檔名
            foreach (FileInfo fi in di.GetFiles("IMG_20180228_215525.jpg"))
            {
                richTextBox1.Text += "1找到 : " + fi.Name + "\n";
            }

            // 搜尋部分檔名
            foreach (FileInfo fi in di.GetFiles("IMG_20180228*"))
            {
                richTextBox1.Text += "2找到 : " + fi.Name + "\n";
            }

            // 搜尋一個資料夾內所有特定格式的檔案
            // 搜尋副檔名 *.jpg *.txt *.*
            foreach (FileInfo fi in di.GetFiles("*.gif"))
            {
                richTextBox1.Text += "3找到 : " + fi.Name + "\n";
            }

            //選出所有符合一定後綴的文件列表
            System.IO.SearchOption search_option = System.IO.SearchOption.AllDirectories;  // 在搜尋作業中包含目前目錄和所有子目錄
            FileInfo[] fis = di.GetFiles("*.*", search_option);
            foreach (FileInfo fi in fis)
            {
                //richTextBox1.Text += "4找到 : " + fi.Name + "\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_file07_Click(object sender, EventArgs e)
        {
            //讀寫類
            //File.ReadAllLines()  // 將純文字檔拆成一行一行的字串陣列
            //File.ReadAllText()  // 將檔案讀取為字串
            //File.ReadAllBytes()
            //File.WriteAllText(filename, 字串);
            //File.WriteAllLines(filename, all_lines2.ToArray());
            //File.WriteAllBytes(filename, data);
            //File.AppendAllText() // 把字串附加到檔案尾端

            //ReadAllText 讀取文件
            //使用ReadAllText可以直接讀取文件中的內容, 格式為:
            //File.ReadAllText(filename)

            //WriteAllText 寫入/建立檔案
            //透過WriteAllText可以將文字寫入檔案(如果檔案不存在, 會自動建立), 格式為:
            //File.WriteAllText(filename, 字串);

            //File的讀寫方法

            string filename = @"D:\_git\vcs\_1.data\______test_files1\__RW\_txt\article.txt";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__RW\_txt\poem.txt";
            filename = @"D:\_git\vcs\_2.vcs\my_vcs_lesson_6\_ReadWriteFile\data\琵琶行.txt";

            //File.ReadAllText()  // 將檔案讀取為字串

            string text = File.ReadAllText(filename, Encoding.Default);
            ///string text = File.ReadAllText(filename);
            richTextBox1.Text += "檔案內容 :\n" + text + "\n";
            richTextBox1.Text += "長度 : " + text.Length.ToString() + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //File.ReadAllLines, 將純文字檔拆成一行一行的字串陣列
            string[] all_lines = File.ReadAllLines(filename, Encoding.Default);

            foreach (string line in all_lines)
            {
                richTextBox1.Text += line + "\n";
            }

            for (int i = 0; i < all_lines.Length; i++)
            {
                richTextBox1.Text += all_lines[i] + "\n";
            }

            string filename2 = "tmp_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".txt";
            File.WriteAllLines(filename2, all_lines.ToArray());
            richTextBox1.Text += "已存檔 : " + filename2 + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            filename = "tmp_myfilename.txt";

            richTextBox1.Text += "把字串附加到檔案尾端, 若無檔案, 會自己建立\n";
            File.AppendAllText(filename, "把字串附加到檔案尾端");
            File.AppendAllText(filename, DateTime.Now + "\n");

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            filename = "tmp_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".default.txt";
            //File.WriteAllText(filename, some_text);
            File.WriteAllText(filename, some_text, Encoding.Default);
            richTextBox1.Text += "已存檔 : " + filename + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //File.ReadAllBytes

            richTextBox1.Text += "File.ReadAllBytes()\n";

            string filename1 = @"D:\_git\vcs\_1.data\______test_files1\test_ReadAllBytes.bmp";
            filename2 = "tmp_test_WriteAllBytes.bmp";

            //讀取資料
            byte[] b = File.ReadAllBytes(filename1);
            richTextBox1.Text += "讀取檔案 : " + filename1 + ", 長度 : " + b.Length.ToString() + "\n";

            //打印資料
            string bytes = string.Empty;
            foreach (byte by in b)
            {
                bytes += by.ToString("X2");
            }
            richTextBox1.Text += bytes;

            //修改資料
            for (int i = 54; i < b.Length; i++)
            {
                if (b[i] == 0xCC)
                    b[i] = 0xFF;
            }

            //寫資料
            File.WriteAllBytes(filename2, b);
            richTextBox1.Text += "寫成檔案" + filename2 + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //將二進位檔讀出顯示出來
            //txtCiphertextFile.Text = filename + "\\ciphertext.dat";
            //txtCiphertext.Text = File.ReadAllBytes(txtCiphertextFile.Text).ToHex(' ');

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個


            /*
            byte[] data_write = new byte[data_read.Length / 2];

            for (int i = 0; i < data_read.Length / 2; i++)
            {
                data_write[i] = data_read[i];
            }

            //寫資料
            //File.WriteAllBytes(filename2, data_write);
            string zzz = Convert.ToString(data_write);
            File.WriteAllText(filename2, zzz);
            richTextBox1.Text += "寫成檔案" + filename2 + "\n";
            */

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            richTextBox1.Text += "用預設編碼開啟\n";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__text\Compressor.c";
            b = File.ReadAllBytes(filename);
            text = Encoding.Default.GetString(b);
            richTextBox1.Text += text + "\n";

            richTextBox1.Text += "用Big5編碼開啟\n";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__text\Compressor.c";
            b = File.ReadAllBytes(filename);
            text = Encoding.GetEncoding("big5").GetString(b);
            richTextBox1.Text += text + "\n";

            richTextBox1.Text += "用gb2312編碼開啟\n";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__text\sc\001川の流れのように.txt";
            b = File.ReadAllBytes(filename);
            text = Encoding.GetEncoding("gb2312").GetString(b);
            richTextBox1.Text += text + "\n";

            richTextBox1.Text += "用shift_jis編碼開啟\n";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__text\jap\饩Ⓚ丗钡冦冦葢轿瘅.txt";
            b = File.ReadAllBytes(filename);
            text = Encoding.GetEncoding("shift_jis").GetString(b);
            richTextBox1.Text += text + "\n";

            richTextBox1.Text += "用utf-8編碼開啟\n";
            filename = @"D:\_git\vcs\_1.data\______test_files1\__text\Form1.cs.txt";
            b = File.ReadAllBytes(filename);
            text = Encoding.UTF8.GetString(b);
            richTextBox1.Text += text + "\n";

            //------------------------------------------------------------  # 60個

            //File.WriteAllBytes

            richTextBox1.Text += "File.WriteAllBytes()\n";

            byte[] data = new byte[16];     //for TC, SC, JP
            byte[] data2 = new byte[18];    //for unicode

            filename1 = "tmp_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".big5.txt";
            filename2 = "tmp_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".gb2312.txt";
            string filename3 = "tmp_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".shift_jis.txt";
            string filename4 = "tmp_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".unicode.txt";

            //都はるみ全曲集２ 	繁体中文(Big5) 	950 	big5 	B3 A3 3F 3F 3F A5 FE A6 B1 B6 B0 A2 B1
            //は C756 る C777 み C766
            byte[] data_1 = { 0xB3, 0xA3, 0xC7, 0x56, 0xC7, 0x77, 0xC7, 0x66, 0xA5, 0xFE, 0xA6, 0xB1, 0xB6, 0xB0, 0xA2, 0xB1 };
            //都はるみ全曲集２ 	简体中文(GB2312) 	936 	gb2312 	B6 BC A4 CF A4 EB A4 DF C8 AB C7 FA BC AF A3 B2
            byte[] data_2 = { 0xB6, 0xBC, 0xA4, 0xCF, 0xA4, 0xEB, 0xA4, 0xDF, 0xC8, 0xAB, 0xC7, 0xFA, 0xBC, 0xAF, 0xA3, 0xB2 };
            //都はるみ全曲集２ 	日语(Shift-JIS) 	932 	shift_jis 	93 73 82 CD 82 E9 82 DD 91 53 8B C8 8F 57 82 51
            byte[] data_3 = { 0x93, 0x73, 0x82, 0xCD, 0x82, 0xE9, 0x82, 0xDD, 0x91, 0x53, 0x8B, 0xC8, 0x8F, 0x57, 0x82, 0x51 };
            //都はるみ全曲集２ 	Unicode 		        1200 	utf-16 		FD 90 6F 30 8B 30 7F 30 68 51 F2 66 C6 96 12 FF     use this
            //都はるみ全曲集２ 	Unicode (Big-Endian) 	1201 	utf-16BE 	90 FD 30 6F 30 8B 30 7F 51 68 66 F2 96 C6 FF 12
            byte[] data_4 = { 0xFD, 0x90, 0x6F, 0x30, 0x8B, 0x30, 0x7F, 0x30, 0x68, 0x51, 0xF2, 0x66, 0xC6, 0x96, 0x12, 0xFF };

            for (int i = 0; i < 16; i++)
                data[i] = data_1[i];

            //寫資料
            File.WriteAllBytes(filename1, data);

            for (int i = 0; i < 16; i++)
            {
                data[i] = data_2[i];
            }

            //寫資料
            File.WriteAllBytes(filename2, data);

            for (int i = 0; i < 16; i++)
            {
                data[i] = data_3[i];
            }

            //寫資料
            File.WriteAllBytes(filename3, data);

            data2[0] = 0xFF;
            data2[1] = 0xFE;
            for (int i = 0; i < 16; i++)
            {
                data2[i + 2] = data_4[i];
            }

            //寫資料
            File.WriteAllBytes(filename4, data2);

            richTextBox1.Text += "\n存檔完成, 檔名 : " + filename1 + "\n";
            richTextBox1.Text += "\n存檔完成, 檔名 : " + filename2 + "\n";
            richTextBox1.Text += "\n存檔完成, 檔名 : " + filename3 + "\n";
            richTextBox1.Text += "\n存檔完成, 檔名 : " + filename4 + "\n";
        }

        //------------------------------------------------------------  # 60個

        // 此方法所接收的兩個字串代表您所要比較的兩個檔案。
        // 如果兩個檔案的內容完全相同，將傳回 True；任何其他
        // 的傳回值都表示這兩個檔案的內容有所差異。
        private bool FileCompare(string file1, string file2)
        {
            // 判斷相同的檔案是否被參考兩次。
            if (file1 == file2)
            {
                return true;
            }

            int file1byte = 0;
            int file2byte = 0;
            using (FileStream fs1 = new FileStream(file1, FileMode.Open), fs2 = new FileStream(file2, FileMode.Open))
            {
                // 檢查檔案大小。如果兩個檔案的大小並不相同，則視為不相同。
                if (fs1.Length != fs2.Length)
                {
                    return false;
                }

                // 逐一比較兩個檔案的每一個位元組，直到發現不相符或已到達檔案尾端為止。

                do
                {
                    // 從每一個檔案讀取一個位元組。
                    file1byte = fs1.ReadByte();  // 讀一拜
                    file2byte = fs2.ReadByte();  // 讀一拜
                }
                while ((file1byte == file2byte) && (file1byte != -1));
            }

            // 傳回比較的結果。在這個時候，只有當兩個檔案
            // 的內容完全相同時，"file1byte" 才會等於 "file2byte"。
            return ((file1byte - file2byte) == 0);
        }

        private void bt_file08_Click(object sender, EventArgs e)
        {
            //比較兩個檔案
            string filename1 = @"D:\_git\vcs\_1.data\______test_files1\compare\aaaa.txt";
            string filename2 = @"D:\_git\vcs\_1.data\______test_files1\compare\bbbb.txt";
            string filename3 = @"D:\_git\vcs\_1.data\______test_files1\compare\ssss.txt";

            if (FileCompare(filename1, filename2) == true)
            {
                richTextBox1.Text += "檔案 " + filename1 + " 和 檔案 " + filename2 + " 相同。\n";
            }
            else
            {
                richTextBox1.Text += "檔案 " + filename1 + " 和 檔案 " + filename2 + " 不同。\n";
            }

            if (FileCompare(filename1, filename3) == true)
            {
                richTextBox1.Text += "檔案 " + filename1 + " 和 檔案 " + filename3 + " 相同。\n";
            }
            else
            {
                richTextBox1.Text += "檔案 " + filename1 + " 和 檔案 " + filename3 + " 不同。\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_file09_Click(object sender, EventArgs e)
        {
            //用 FileInfo 的方法 讀寫檔案

            //新增檔案, 指定路徑建立檔案
            string filename = @"_tmp_aaaa.txt";
            FileInfo fi = new FileInfo(filename);

            FileStream fs = fi.Create();  // 用Create方法新增一個檔案
            fs.Close();//關閉檔案

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            filename = @"_tmp_bbbb.txt";
            fi = new FileInfo(filename);

            string text;
            StreamReader sr;
            StreamWriter sw;

            //1.寫入
            sw = fi.CreateText();  //開啟新檔
            text = "寫入AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA";
            //將輸入的資料覆蓋原檔並重新寫入
            sw.WriteLine(text);
            sw.Flush();
            sw.Close();

            //2.附加 
            sw = fi.AppendText();   //開啟舊檔
            text = "附加AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA";
            //將輸入的資料附加到資料檔的最後
            sw.WriteLine(text);
            sw.Flush();
            sw.Close();

            //以唯讀模式開檔
            sr = fi.OpenText();  //以唯讀模式開檔
            Console.WriteLine("資料檔內容如下：");
            Console.WriteLine(sr.ReadToEnd());//讀出資料
            sr.Close();

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //複製檔案
            filename = @"_tmp_cccc.txt";
            //目的檔案「Text.txttmp」
            String tagPath = filename + "tmp";
            fi = new FileInfo(filename);

            //以CopyTo方法複製檔案
            //fi.CopyTo(tagPath);  NG
            richTextBox1.Text += filename + " 已複製\n";

            filename = @"_tmp_dddd.txt";
            fi = new FileInfo(filename);
            //fi.Rename("test2.txt");
        }

        //------------------------------------------------------------  # 60個

        private void bt_file10_Click(object sender, EventArgs e)
        {
            //顯示檔案大小

            //lblFileSize.Text = fi.Length.ToFileSizeApi();
            //int size = 12345678;
            //richTextBox1.Text += "size = " + size.tofil

            string filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";

            FileInfo fi = new FileInfo(filename);
            richTextBox1.Text += fi.Length.ToString() + "\n";
            richTextBox1.Text += fi.Length.ToFileSizeApi() + "\n";

            int file_size = 12345678;   // double 才可以用 ToFileSize
            richTextBox1.Text += "file_size = " + file_size.ToString() + "\n";
            richTextBox1.Text += "file_size = " + ((double)file_size).ToFileSize() + "\n";
        }

        private void bt_file11_Click(object sender, EventArgs e)
        {
            //MediaInfo
            string filename = @"D:\_git\vcs\_1.data\______test_files1\_video\鹿港.mp4";
            get_MediaInfo(filename);

            //MediaInfo
            filename = @"D:\_git\vcs\_1.data\______test_files1\_mp3\02 渡り鳥仁義(1984.07.01-候鳥仁義).mp3";
            get_MediaInfo(filename);
        }

        //------------------------------------------------------------  # 60個

        public class DiskInfo
        {
            public string SerialNumber;
            public string PNPDeviceID;
            public long Size;

            public override string ToString()
            {
                string DeviceKey = SerialNumber + "|" + Size.ToString() + "|" + PNPDeviceID;
                return SerialNumber + "|" + Size.ToString() + "|" + PNPDeviceID;
            }
        }

        private void bt_file12_Click(object sender, EventArgs e)
        {
            // 測試 Device Key
            richTextBox1.Text += "測試 Device Key\n";

            List<DiskInfo> disks = new List<DiskInfo>();

            ManagementObjectSearcher searcher = new ManagementObjectSearcher("SELECT * FROM Win32_DiskDrive");

            foreach (ManagementObject mo in searcher.Get())
            {
                DiskInfo info = new DiskInfo();

                info.SerialNumber = Convert.ToString(mo["SerialNumber"]).Trim();

                info.PNPDeviceID = Convert.ToString(mo["PNPDeviceID"]);

                info.Size = Convert.ToInt64(mo["Size"]);

                disks.Add(info);
            }

            foreach (DiskInfo d in disks)
            {
                richTextBox1.Text += "SN   = " + d.SerialNumber + "\n";
                richTextBox1.Text += "SIZE = " + d.Size + "\n";
                richTextBox1.Text += "PNP  = " + d.PNPDeviceID + "\n";
            }

            //------------------------------------------------------------  # 60個

            //由磁碟分割區取得硬碟序號 Win32_LogicalDisk => Win32_DiskPartition => Win32_DiskDrive

            string driveLetter = "D:";

            searcher = new ManagementObjectSearcher("ASSOCIATORS OF {Win32_LogicalDisk.DeviceID='" + driveLetter + "'} WHERE AssocClass=Win32_LogicalDiskToPartition");

            foreach (ManagementObject partition in searcher.Get())
            {
                ManagementObjectSearcher searcher2 = new ManagementObjectSearcher("ASSOCIATORS OF {Win32_DiskPartition.DeviceID='" + partition["DeviceID"] + "'} WHERE AssocClass=Win32_DiskDriveToDiskPartition");

                foreach (ManagementObject disk in searcher2.Get())
                {
                    richTextBox1.Text += "SN=" + disk["SerialNumber"] + "\r\nSize=" + disk["Size"] + "\r\nPNP=" + disk["PNPDeviceID"] + "\n";
                }
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_dir00_Click(object sender, EventArgs e)
        {
            //Directory 的方法
            /*            
            Directory.Exists()  // 確認資料夾是否存在
            Directory.CreateDirectory()  // 新增資料夾
            Directory.Move()
            Directory.Delete()
            Directory.GetParent()  // 由資料夾取得上層資料夾
            Directory.GetDirectories()  // 取得指定目錄中子目錄的名稱
            Directory.GetFiles()  // 取得指定目錄中檔案的名稱
            Directory.GetCurrentDirectory()  // 目前所在路徑, 目前工作目錄
            Directory.SetCurrentDirectory()  // 設定工作目錄
            Directory.GetLastWriteTime()  // 資料夾最後修改時間
            Directory.SetLastWriteTime()
            */

            //取得目前工作目錄

            richTextBox1.Text += "目前工作目錄 : " + Environment.CurrentDirectory + "\n";

            string currentPath = Directory.GetCurrentDirectory();  // 目前工作目錄
            richTextBox1.Text += "目前工作目錄 : " + currentPath + "\n";

            //Directory.SetCurrentDirectory("D:\\");  // 設定工作目錄


            string foldername = @"D:\_git\vcs\_1.data\______test_files3";

            richTextBox1.Text += "資料夾 : " + foldername + "\n";
            richTextBox1.Text += "上層資料夾 : " + Directory.GetParent(foldername) + "\n";

            //開啟檔案總管
            if (Directory.GetParent(foldername) == null)
            {
                richTextBox1.Text += "是根目錄 不要擷取其父目錄的路徑\n";
            }
            else
            {
                richTextBox1.Text += "不是根目錄\n";
                richTextBox1.Text += Directory.GetParent(foldername).ToString() + "\n";  // GetParent 擷取其父目錄的路徑
            }

            //------------------------------------------------------------  # 60個

            if (Directory.Exists(foldername) == false)  // 確認資料夾是否存在
            {
                richTextBox1.Text += "資料夾: " + foldername + " 不存在\n";
            }
            else
            {
                richTextBox1.Text += "資料夾: " + foldername + " 存在\n";
            }

            //------------------------------------------------------------  # 60個

            //未完成
            string foldername_old = @"D:/_git/vcs/_1.data/______test_files_file_name1";
            string foldername_new = @"D:/_git/vcs/_1.data/______test_files_file_name2";
            if (Directory.Exists(foldername_old) == false)  // 確認資料夾是否存在
            {
                richTextBox1.Text += "原始資料夾: " + foldername_old + " 不存在, 不能拷貝\n";
                return;
            }

            if (Directory.Exists(foldername_new) == false)  // 確認資料夾是否存在
            {
                //複製
            }
            else
            {
                richTextBox1.Text += "目的資料夾: " + foldername_new + " 已存在, 不能拷貝\n";
                return;
            }

            //------------------------------------------------------------  # 60個

            string Foldername_old = @"D:/_git/vcs/_1.data/______test_files_file_name2";
            string Foldername_new = @"D:/_git/vcs/_1.data/______test_files_file_name3";
            if (Directory.Exists(Foldername_old) == false)  // 確認資料夾是否存在
            {
                richTextBox1.Text += "原始資料夾: " + Foldername_old + " 不存在, 不能拷貝\n";
                return;
            }

            if (Directory.Exists(Foldername_new) == true)  // 確認資料夾是否存在
            {
                richTextBox1.Text += "目的資料夾: " + Foldername_new + " 已存在, 不能拷貝\n";
                return;
            }

            Directory.Move(Foldername_old, Foldername_new);  // 資料夾改名
            richTextBox1.Text += "移動/更名 完成，從原始資料夾: " + Foldername_old + " 到目的資料夾: " + Foldername_new + "\n";

            //移動資料夾，從 sourceDirName 移動到 destDirName
            string sourceDirName = @"D:\_git\vcs\_1.data\______test_files1\folder2";
            string destDirName = @"D:\_git\vcs\_1.data\______test_files1\folder22";

            if (Directory.Exists(sourceDirName) == true)  // 確認資料夾是否存在
            {
                if (Directory.Exists(destDirName) == false)  // 確認資料夾是否存在
                {
                    Directory.Move(sourceDirName, destDirName);  // 資料夾改名
                    richTextBox1.Text += "已移動資料夾: " + sourceDirName + " 到 " + destDirName + "\n";
                }
                else
                {
                    richTextBox1.Text += "資料夾: " + destDirName + " 已存在\n";
                }
            }
            else
            {
                richTextBox1.Text += "資料夾: " + sourceDirName + " 不存在\n";
            }
        }

        private void bt_dir01_Click(object sender, EventArgs e)
        {
            //DirectoryInfo 的方法

            string foldername = @"D:\_git\vcs\_1.data\______test_files1\__pic";
            foldername = @"D:\_git\vcs\_1.data\______test_files1\compare";
            get_DirectoryInfo(foldername);

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //取得磁碟檔案資料
            // 由檔案取得檔案所在磁碟
            DriveInfo drive_info = new DriveInfo(@"D:\_git\vcs\_1.data\______test_files1");
            richTextBox1.Text += "由檔案取得檔案所在磁碟 : " + drive_info.RootDirectory + "\n";

            // Get the root directory and print out some information about it.
            DirectoryInfo dinfo9 = drive_info.RootDirectory;
            richTextBox1.Text += "根目錄 : " + dinfo9.Attributes.ToString() + "\n";

            // 找資料夾, 一層
            DirectoryInfo[] dis = dinfo9.GetDirectories("*.*");  // 由DI取得DI陣列, 一層資料夾資訊

            foreach (DirectoryInfo di in dis)
            {
                get_DirectoryInfo(di);
            }

            //------------------------------------------------------------  # 60個

            //遍歷文件夾實例 1

            //獲取指定目錄下的所有子目錄及檔案類型

            foldername = @"D:\_git\vcs\_1.data\______test_files1\__pic\_book_magazine";

            DirectoryInfo dinfo = new DirectoryInfo(foldername);

            FileSystemInfo[] fsinfos = dinfo.GetFileSystemInfos();  // 獲取所有的文件
            foreach (FileSystemInfo fsinfo in fsinfos)  // 遍歷獲取到的文件
            {
                if (fsinfo is DirectoryInfo)    //判斷是否文件夾
                {
                    //使用獲取的文件夾名稱實例化DirectoryInfo對象
                    DirectoryInfo dirinfo = new DirectoryInfo(fsinfo.FullName);
                    richTextBox1.Text += dirinfo.Name + "\t" + dirinfo.FullName + "\t" + dirinfo.CreationTime.ToShortDateString() + "\n";
                }
                else
                {
                    //使用獲取的文件名稱實例化FileInfo對象
                    FileInfo finfo = new FileInfo(fsinfo.FullName);
                    richTextBox1.Text += finfo.Name + "\t" + finfo.FullName + "\t" + finfo.Length.ToString() + "\t" + finfo.CreationTime.ToShortDateString() + "\n";
                }
            }

            //------------------------------------------------------------  # 60個

            //使用递归法删除文件夹中的所有文件
            foldername = @"D:\_git\vcs\_1.data\______test_files1\compare";

            DirectoryInfo dinfo2 = new DirectoryInfo(foldername);//创建DirectoryInfo对象
            //FileSystemInfo[]
            fsinfos = dinfo2.GetFileSystemInfos();  // 獲取所有的文件
            for (int i = 0; i < fsinfos.Length; i++)//遍歷獲取到的文件
            {
                FileInfo finfo = new FileInfo(foldername + "\\" + fsinfos[i].ToString());//创建FileInfo对象
                //finfo.Delete();  // 刪除檔案
                richTextBox1.Text += "偽刪除 " + foldername + "\\" + fsinfos[i].ToString() + "\n";
            }
            richTextBox1.Text += "删除成功\n";

            //------------------------------------------------------------  # 60個

            foldername = @"D:\_git\vcs\_1.data\______test_files1\compare";

            // 建立DirectoryInfo類別的dinfo3物件，可用來操作資料夾目錄
            DirectoryInfo dinfo3 = new DirectoryInfo(foldername);
            if (dinfo3.Exists)
            {	// 判斷目錄是否存在
                richTextBox1.Text += foldername + ", 路徑存在, 不建立目錄\n";
            }
            else
            {
                richTextBox1.Text += foldername + ", 路徑不存在，建立目錄\n";
                dinfo3.Create();	// 建立目錄
                dinfo3.Refresh();	// 重新整理目錄
            }

            //刪除 資料夾
            try
            {
                dinfo3.Delete();	       // 刪除檔案
                richTextBox1.Text += "刪除成功" + "\n";
            }
            catch (Exception ex)   // 刪除檔案失敗會產生例外
            {
                richTextBox1.Text += "刪除失敗" + "\n";
                richTextBox1.Text += ex.Message + "\n";  // 顯示例外訊息
            }
            richTextBox1.Text += "------------------------------\n";  // 30個

            foldername = @"D:\_git\vcs\_1.data\______test_files1\compare";

            DirectoryInfo dinfo4 = new DirectoryInfo(foldername);
            richTextBox1.Text += dinfo4.FullName + ", 資料夾下的子資料夾如下 :\n";

            // 找資料夾, 一層
            //DirectoryInfo[]
            dis = dinfo4.GetDirectories();  // 傳回目前目錄的子目錄, 一層

            richTextBox1.Text += "子目錄 :\n";
            foreach (DirectoryInfo di in dis)
            {
                get_DirectoryInfo(di);
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_dir02_Click(object sender, EventArgs e)
        {
            // Directory.GetFiles()  // 取得指定目錄中檔案的名稱, 撈出資料夾內的檔案(一層)

            string foldername = @"D:\_git\vcs\_1.data\______test_files3";

            // 找檔案, 一層, 全部
            string[] filenames = Directory.GetFiles(foldername);  // 取得指定目錄中檔案的名稱
            show_filenames(filenames);

            //------------------------------------------------------------  # 60個

            // 找檔案, 一層, 指名jpg檔
            filenames = Directory.GetFiles(foldername, "*.jpg");  // 取得指定目錄中檔案的名稱, 指定副檔名
            show_filenames(filenames);

            //------------------------------------------------------------  # 60個

            richTextBox1.Text += "撈出資料夾內特定類型的檔案\t一層/多層\n";
            //SearchOption
            //  TopDirectoryOnly = 0,
            //      只在搜尋中包含目前目錄。
            //  AllDirectories = 1,
            //      在搜尋作業中包含目前目錄和所有子目錄。
            //      這個選項會在搜尋中包含重新剖析點 (例如掛接磁碟和符號連結)。

            // 一層
            System.IO.SearchOption search_option = System.IO.SearchOption.TopDirectoryOnly;  // 只在搜尋中包含目前目錄

            // 多層
            search_option = System.IO.SearchOption.AllDirectories;  // 在搜尋作業中包含目前目錄和所有子目錄

            // 找檔案, 一層/多層
            filenames = Directory.GetFiles(foldername, "*.*", search_option);
            show_filenames(filenames);
        }

        //------------------------------------------------------------  # 60個

        private void bt_dir03_Click(object sender, EventArgs e)
        {
            //資料夾最後修改時間

            string foldername = @"D:\_git\vcs\_2.vcs\my_vcs_lesson_c_example\_bookbook\";

            //取得資料夾最後一次被存取的時間
            DateTime dt = Directory.GetLastWriteTime(foldername);  // 資料夾最後修改時間
            richTextBox1.Text += "資料夾建立的時間 : " + dt + "\n";

            richTextBox1.Text += "更新資料夾最後修改時間\n";

            //更新時間, touch
            Directory.SetLastWriteTime(foldername, DateTime.Now);  // touch
            dt = Directory.GetLastWriteTime(foldername);  // 資料夾最後修改時間
            richTextBox1.Text += "最後存取時間 : " + dt + "\n";
        }

        //------------------------------------------------------------  # 60個

        private void bt_dir04_Click(object sender, EventArgs e)
        {
            //Path的方法

            /*            
            Path.GetFullPath()完整路徑檔名
            Path.GetDirectoryName()路徑
            Path.GetFileName()檔名(包含副檔名)
            Path.GetFileNameWithoutExtension()檔名(不包含副檔名)
            Path.GetExtension()取得副檔名 包含.
            Path.GetPathRoot()根目錄
            Path.Combine()

            Path.GetRandomFileName()取得任意檔名
            Path.GetTempFileName()取得臨時檔名
            Path.GetTempPath()取得臨時路徑
            */

            richTextBox1.Text += "取得隨機檔名 : " + Path.GetRandomFileName() + "\n";
            richTextBox1.Text += "取得臨時檔名 : " + Path.GetTempFileName() + "\n";
            richTextBox1.Text += "取得臨時路徑 : " + Path.GetTempPath() + "\n";

            string filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";

            if (File.Exists(filename) == true)  // 確認檔案是否存在
            {
                //檔案資訊
                richTextBox1.Text += "完整路徑檔名 : " + Path.GetFullPath(filename) + "\n";  // 取得路徑

                richTextBox1.Text += "路徑 : " + Path.GetDirectoryName(filename) + "\n";
                richTextBox1.Text += "檔名(包含副檔名) : " + Path.GetFileName(filename) + "\n";
                richTextBox1.Text += "檔名(不包含副檔名) : " + Path.GetFileNameWithoutExtension(filename) + "\n";
                richTextBox1.Text += "副檔名 : " + Path.GetExtension(filename) + "\n";  // 取得副檔名 包含.
                richTextBox1.Text += "根目錄 : " + Path.GetPathRoot(filename) + "\n";  // 取得根目錄

                richTextBox1.Text += "修改成完整時間檔名 : " + Path.GetDirectoryName(filename) + "\\" + Path.GetFileNameWithoutExtension(filename) + DateTime.Now.ToString("_yyyyMMdd_HHmmss") + Path.GetExtension(filename) + "\n";
                richTextBox1.Text += "修改成時間檔名 : " + Path.GetFileNameWithoutExtension(filename) + DateTime.Now.ToString("_yyyyMMdd_HHmmss") + Path.GetExtension(filename) + "\n";
            }

            //------------------------------------------------------------  # 60個

            //Path.Combine()

            filename = Path.GetFullPath(Path.Combine(Application.StartupPath, @"..\..")) + @"\Form1.cs";
            richTextBox1.Text += filename + "\n";

            filename = Path.GetFullPath(Path.Combine(Application.StartupPath, "..\\..")) + "\\Form1.cs";
            richTextBox1.Text += filename + "\n";

            //取得本程式之Form1.cs所在的資料夾
            string dirname = Path.GetFullPath(Path.Combine(Application.StartupPath, @"..\..\"));
            richTextBox1.Text += dirname + "\n";

            //由檔案取出檔案路徑
            filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
            string filename2 = "picture1111.jpg";
            string new_filename = Path.Combine(Path.GetDirectoryName(filename), filename2);
            richTextBox1.Text += "new_filename : " + new_filename + "\n";

            /*
            讀Form1.cs所在位置的檔案純文字檔：
            string filename = Path.Combine(Application.StartupPath, "..\\..");
            //------------------------------------------------------------  # 60個
            */
            string filename3 = Path.Combine(Application.StartupPath, @"..\..\Form1.cs");
            richTextBox1.Text += "filename : " + filename3 + "\n";

            //------------------------------------------------------------  # 60個

            richTextBox1.Text += "資料夾 : " + foldername + "\n";
            richTextBox1.Text += "短檔名 : " + filename + "\n";
            richTextBox1.Text += "改名後的長檔名 : " + Path.Combine(foldername, filename.ToString().Replace("(", "").Replace(")", "")) + "\n";
            // 檔案重新命名
            //File.Move(Path.Combine(foldername, filename), Path.Combine(foldername, filename.ToString().Replace("(", "").Replace(")", "")));
        }

        //------------------------------------------------------------  # 60個

        FileStream FormerOpen;
        FileStream ToFileOpen;
        /// <param FormerFile="string">源文件路徑</param>
        /// <param toFile="string">目的文件路徑</param> 
        /// <param SectSize="int">傳輸大小</param> 
        private void CopyFile(string FormerFile, string toFile, int SectSize)
        {
            FileStream fileToCreate = new FileStream(toFile, FileMode.Create);		//建立目的文件，如果已存在將被覆蓋
            fileToCreate.Close();										//關閉所有資源
            fileToCreate.Dispose();										//釋放所有資源
            FormerOpen = new FileStream(FormerFile, FileMode.Open, FileAccess.Read);//以只讀方式打開源文件
            ToFileOpen = new FileStream(toFile, FileMode.Append, FileAccess.Write);	//以寫方式打開目的文件
            //根據一次傳輸的大小，計算傳輸的個數
            int FileSize;												//要拷貝的文件的大小
            //如果分段拷貝，即每次拷貝內容小於文件總長度
            if (SectSize < FormerOpen.Length)
            {
                byte[] buffer = new byte[SectSize];							//根據傳輸的大小，定義一個字節數組
                int copied = 0;										//記錄傳輸的大小
                while (copied <= ((int)FormerOpen.Length - SectSize))			//拷貝主體部分
                {
                    FileSize = FormerOpen.Read(buffer, 0, SectSize);			//從0開始讀，每次最大讀SectSize
                    FormerOpen.Flush();								//清空快取
                    ToFileOpen.Write(buffer, 0, SectSize);					//向目的文件寫入字節
                    ToFileOpen.Flush();									//清空快取
                    ToFileOpen.Position = FormerOpen.Position;				//使源文件和目的文件流的位置相同
                    copied += FileSize;									//記錄已拷貝的大小
                }
                int left = (int)FormerOpen.Length - copied;						//取得剩餘大小
                FileSize = FormerOpen.Read(buffer, 0, left);					//讀取剩餘的字節
                FormerOpen.Flush();									//清空快取
                ToFileOpen.Write(buffer, 0, left);							//寫入剩餘的部分
                ToFileOpen.Flush();									//清空快取
            }
            //如果整體拷貝，即每次拷貝內容大於文件總長度
            else
            {
                byte[] buffer = new byte[FormerOpen.Length];				//取得文件的大小
                FormerOpen.Read(buffer, 0, (int)FormerOpen.Length);			//讀取源文件的字節
                FormerOpen.Flush();									//清空快取
                ToFileOpen.Write(buffer, 0, (int)FormerOpen.Length);			//寫放字節
                ToFileOpen.Flush();									//清空快取
            }
            FormerOpen.Close();										//釋放所有資源
            ToFileOpen.Close();										//釋放所有資源
            richTextBox1.Text += "文件複製完成\n";
        }

        private void bt_dir05_Click(object sender, EventArgs e)
        {
            //拷貝檔案, 限定拷貝大小, 每次拷貝1024拜

            string filename1 = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
            string filename2 = Application.StartupPath + "\\jpg_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".jpg";

            CopyFile(filename1, filename2, 1024);
        }

        //------------------------------------------------------------  # 60個

        private const int MODE1 = 0x01;
        private const int MODE2 = 0x02;

        void copy_file(int mode)
        {
            richTextBox1.Text += "時間 : " + DateTime.Now.ToString() + "\n";
            //取得檔案資訊
            string filename = "G:\\191128-1008.mp4";
            long filesize = 0;

            FileInfo fi = new FileInfo(filename);
            if (fi.Exists == true)      //確認檔案是否存在
            {
                richTextBox1.Text += "檔案大小：" + fi.Length.ToString() + "\n";
                filesize = fi.Length;

                Stopwatch stopwatch = new Stopwatch();
                stopwatch.Start();

                FileStream sourceFile = new FileStream(filename, FileMode.Open, FileAccess.Read);
                //sourceFile 來源檔要先在該路徑中準備好

                FileStream targetFile = new FileStream(@"G:\tmp.mp4", FileMode.Create, FileAccess.Write);

                if (mode == MODE1)
                {
                    int bb = -1;
                    while ((bb = sourceFile.ReadByte()) != -1)  // 讀一拜
                    {
                        //一次1 byte的讀
                        targetFile.WriteByte((byte)bb);
                    }
                }
                else
                {
                    int count = -1;
                    byte[] bb = new byte[10240];
                    while ((count = sourceFile.Read(bb, 0, bb.Length)) > 0)
                    {
                        //一次讀10240個byte，相當於10k，效率較佳
                        targetFile.Write(bb, 0, bb.Length);
                    }
                }
                sourceFile.Close();
                targetFile.Close();

                stopwatch.Stop();
                richTextBox1.Text += "檔案大小: " + (filesize / 1024 / 1024).ToString() + " MB\n";
                richTextBox1.Text += "複製完畢！ 耗時: " + stopwatch.Elapsed.TotalSeconds.ToString() + " 秒\n";
                richTextBox1.Text += "速率: " + (filesize / 1024 / 1024 / stopwatch.Elapsed.TotalSeconds).ToString() + " MB/sec\n";
            }
            else
            {
                richTextBox1.Text += "檔案: " + filename + " 不存在\n";
            }
            richTextBox1.Text += "時間 : " + DateTime.Now.ToString() + "\n";
        }

        private void bt_dir06_Click(object sender, EventArgs e)
        {
            //拷貝檔案1
            copy_file(MODE1);

            //拷貝檔案2
            copy_file(MODE2);
        }

        //------------------------------------------------------------  # 60個

        //根據文件頭判斷檔案類型 ST

        // 根據文件頭判斷檔案類型
        private string getFileType(string filename)
        {
            try
            {
                FileStream fs = new FileStream(filename, FileMode.Open, FileAccess.Read);
                BinaryReader br = new BinaryReader(fs);
                string fileClass;
                byte buffer;
                buffer = br.ReadByte();  // 讀一拜
                fileClass = buffer.ToString();
                buffer = br.ReadByte();  // 讀一拜
                fileClass += buffer.ToString();
                br.Close();
                fs.Close();

                //richTextBox1.Text += "fileClass == " + fileClass + "\t";

                if (fileClass == "255216")
                    return "jpg";
                else if (fileClass == "7173")
                    return "gif";
                else if (fileClass == "13780")
                    return "png";
                else if (fileClass == "6677")
                    return "bmp";
                else if (fileClass == "80114")
                    return "csv";
                else if (fileClass == "6063")
                    return "xml";
                else if (fileClass == "3780")
                    return "pdf";
                else if (fileClass == "4948")
                    return "txt";
                else if (fileClass == "8075")
                    return "zip";
                else if (fileClass == "XXXX")
                    return "XXXX";
                else if (fileClass == "XXXX")
                    return "XXXX";
                else if (fileClass == "XXXX")
                    return "XXXX";
                else if (fileClass == "XXXX")
                    return "XXXX";
                else
                {
                    return fileClass + "\tunknown";
                }
                // 7790是exe,8297是rar 
            }
            catch
            {
                return "unknown";
            }
        }

        private void bt_dir07_Click(object sender, EventArgs e)
        {
            //根據文件頭判斷檔案類型
            string filename = @"D:\_git\vcs\_1.data\______test_files1\__pic\_anime\_哆啦A夢\doraemon1.jpg";
            string result = getFileType(filename);
            richTextBox1.Text += "File Type : " + result + "\n";
        }

        //根據文件頭判斷檔案類型 SP

        //------------------------------------------------------------  # 60個

        void check_filetype(string filename)
        {
            int len = 10;
            int[] data = new int[len];
            string builtHex = string.Empty;
            using (Stream S = File.OpenRead(filename))
            {
                for (int i = 0; i < 10; i++)
                {
                    data[i] = S.ReadByte();  // 讀一拜
                    builtHex += data[i].ToString("X2") + " ";
                }
                richTextBox1.Text += "data : " + builtHex + "\n";
                if ((data[0] == 0x89) && (data[1] == 'P') && (data[2] == 'N') && (data[3] == 'G'))
                {
                    richTextBox1.Text += "PNG 檔案\n";
                }
                else if ((data[6] == 'J') && (data[7] == 'F') && (data[8] == 'I') && (data[9] == 'F'))
                {
                    richTextBox1.Text += "JPG 檔案\n";
                }
                else if ((data[0] == 'G') && (data[1] == 'I') && (data[2] == 'F') && (data[9] == '8') && (data[9] == '9'))
                {
                    richTextBox1.Text += "GIF 檔案\n";
                }
                else if ((data[0] == 'B') && (data[1] == 'M'))
                {
                    richTextBox1.Text += "BMP 檔案\n";
                }
                else if ((data[0] == 0xFF) && (data[1] == 0xFE))
                {
                    richTextBox1.Text += " 純文字Unicode 檔案\n";
                }
                else if ((data[0] == 'I') && (data[1] == 'D') && (data[2] == '3'))
                {
                    richTextBox1.Text += "MP3 檔案\n";
                }
                else
                {
                    richTextBox1.Text += "其他 檔案\n";
                }
            }
        }

        private void bt_dir08_Click(object sender, EventArgs e)
        {
            //偵測原始檔案類型

            string filename1 = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
            string filename2 = @"C:\_git\vcs\_1.data\______test_files1\__RW\_csv\covid19_data2021_06_27.part.csv";
            string filename3 = @"C:\_git\vcs\_1.data\______test_files1\__RW\_xml\person.xml";
            string filename4 = @"C:\_git\vcs\_1.data\______test_files1\_anime\cat\cat1.png";
            string filename5 = @"C:\_git\vcs\_1.data\______test_files1\__RW\_word\word_for_vcs_ReadWrite_WORD.doc";
            string filename6 = @"C:\_git\vcs\_1.data\______test_files1\__RW\_mdb\db_09.mdb";
            string filename7 = @"C:\_git\vcs\_1.data\______test_files1\_case1\_case1a\_case1aa\eula.3081a.txt";
            string filename8 = @"C:\_git\vcs\_1.data\______test_files1\__RW\_ini\ConnectString.ini";

            check_filetype(filename1);
            //check_filetype(filename2);
            //check_filetype(filename3);
            //check_filetype(filename4);
            //check_filetype(filename5);
            //check_filetype(filename6);
            //check_filetype(filename7);
            //check_filetype(filename8);
        }

        //------------------------------------------------------------  # 60個

        //取得檔案類型 ST

        //在shell32.dll導入函數SHGetFileInfo
        [DllImport("shell32.dll", EntryPoint = "SHGetFileInfo")]
        public static extern int GetFileInfo(string pszPath, int dwFileAttributes, ref FileInfomation psfi, int cbFileInfo, int uFlags);

        //定義SHFILEINFO結構(名字隨便起，這裡用FileInfomation)
        [StructLayout(LayoutKind.Sequential)]
        public struct FileInfomation
        {
            public IntPtr hIcon;
            public int iIcon;
            public int dwAttributes;

            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 260)]
            public string szDisplayName;

            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 80)]
            public string szTypeName;
        }

        //定義文件屬性標識
        public enum FileAttributeFlags : int
        {
            FILE_ATTRIBUTE_READONLY = 0x00000001,
            FILE_ATTRIBUTE_HIDDEN = 0x00000002,
            FILE_ATTRIBUTE_SYSTEM = 0x00000004,
            FILE_ATTRIBUTE_DIRECTORY = 0x00000010,
            FILE_ATTRIBUTE_ARCHIVE = 0x00000020,
            FILE_ATTRIBUTE_DEVICE = 0x00000040,
            FILE_ATTRIBUTE_NORMAL = 0x00000080,
            FILE_ATTRIBUTE_TEMPORARY = 0x00000100,
            FILE_ATTRIBUTE_SPARSE_FILE = 0x00000200,
            FILE_ATTRIBUTE_REPARSE_POINT = 0x00000400,
            FILE_ATTRIBUTE_COMPRESSED = 0x00000800,
            FILE_ATTRIBUTE_OFFLINE = 0x00001000,
            FILE_ATTRIBUTE_NOT_CONTENT_INDEXED = 0x00002000,
            FILE_ATTRIBUTE_ENCRYPTED = 0x00004000
        }

        //定義獲取資源標識
        public enum GetFileInfoFlags : int
        {
            SHGFI_ICON = 0x000000100,     // get icon
            SHGFI_DISPLAYNAME = 0x000000200,     // get display name
            SHGFI_TYPENAME = 0x000000400,     // get type name
            SHGFI_ATTRIBUTES = 0x000000800,     // get attributes
            SHGFI_ICONLOCATION = 0x000001000,     // get icon location
            SHGFI_EXETYPE = 0x000002000,     // return exe type
            SHGFI_SYSICONINDEX = 0x000004000,     // get system icon index
            SHGFI_LINKOVERLAY = 0x000008000,     // put a link overlay on icon
            SHGFI_SELECTED = 0x000010000,     // show icon in selected state
            SHGFI_ATTR_SPECIFIED = 0x000020000,     // get only specifIEd attributes
            SHGFI_LARGEICON = 0x000000000,     // get large icon
            SHGFI_SMALLICON = 0x000000001,     // get small icon
            SHGFI_OPENICON = 0x000000002,     // get open icon
            SHGFI_SHELLICONSIZE = 0x000000004,     // get shell size icon
            SHGFI_PIDL = 0x000000008,     // pszPath is a pidl
            SHGFI_USEFILEATTRIBUTES = 0x000000010,     // use passed dwFileAttribute
            SHGFI_ADDOVERLAYS = 0x000000020,     // apply the appropriate overlays
            SHGFI_OVERLAYINDEX = 0x000000040      // Get the index of the overlay
        }

        private string GetTypeName(string fileName)
        {
            FileInfomation fileInfo = new FileInfomation();  //初始化FileInfomation結構

            //調用GetFileInfo函數，最後一個參數說明獲取的是檔案類型(SHGFI_TYPENAME)
            int res = GetFileInfo(fileName, (int)FileAttributeFlags.FILE_ATTRIBUTE_NORMAL, ref fileInfo, Marshal.SizeOf(fileInfo), (int)GetFileInfoFlags.SHGFI_TYPENAME);

            return fileInfo.szTypeName;
        }

        private void bt_dir09_Click(object sender, EventArgs e)
        {
            //取得檔案類型
            string filename = @"D:\_git\vcs\_1.data\______test_files1\picture1.jpg";
            string fileTypeName = GetTypeName(filename);

            richTextBox1.Text += "檔案 : " + filename + "\n";
            richTextBox1.Text += "檔案類型 : " + fileTypeName + "\n";
        }
        //取得檔案類型 SP

        //------------------------------------------------------------  # 60個

        private void bt_dir10_Click(object sender, EventArgs e)
        {
        }

        //------------------------------------------------------------  # 60個

        private void bt_dir11_Click(object sender, EventArgs e)
        {
        }

        //------------------------------------------------------------  # 60個

        private void bt_dir12_Click(object sender, EventArgs e)
        {
            //轉出
            string foldername = @"D:\_git\vcs\_1.data\______test_files3";

            richTextBox1.Text += "方法1, 以此為準\n";

            flag_export_file = true;  // 匯出檔名
            show_item_location_listview();

            message = string.Empty;
            ProcessDirectory(foldername);
            richTextBox1.Text += message;  // 印出結果

            flag_export_file = false;  // 匯出檔名
            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            richTextBox1.Text += "方法2\n";
            ProcessDirectoryInfo(foldername);

            return;

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            foldername = @"D:\_git\vcs\_1.data\______test_files3";

            richTextBox1.Text += "所有檔案\n";
            string[] filenames1 = Directory.GetFileSystemEntries(foldername);
            show_filenames(filenames1);

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            richTextBox1.Text += "限定檔案 *.txt\n";
            string[] filenames2 = Directory.GetFileSystemEntries(foldername, "*.txt");
            show_filenames(filenames2);

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            richTextBox1.Text += "只撈一層所有檔案\n";
            //只撈一層的所有檔案
            foreach (string fname in System.IO.Directory.GetFileSystemEntries(foldername))
            {
                richTextBox1.Text += fname + "\n";
                if (File.Exists(fname))
                {
                    richTextBox1.Text += "檔案 : " + fname + "\n";
                }
                else if (Directory.Exists(fname))
                {
                    richTextBox1.Text += "資料夾 : " + fname + "\n";
                }
                else
                {
                    richTextBox1.Text += "非合法路徑或檔案\n";
                }
            }
        }

        //------------------------------------------------------------  # 60個

        // 找資料夾, 全/空/小
        void show_file_info_dir(List<MyFileInfo> fileinfos, int sort_item, bool sort_type, ListView lv)
        {
            //sort_type  // false : ASCENDING, true : DESCENDING

            //排序 由小到大
            //fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });

            //排序 由大到小  在return的地方多個負號
            //fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });

            lv.Items.Clear();

            if (sort_item == -1)
            {
                richTextBox1.Text += "無排序\n";
            }
            else if (sort_item == 0)
            {
                richTextBox1.Text += "依檔名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filepath.CompareTo(y.filepath); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filepath.CompareTo(y.filepath); });
                }
            }
            else
            {
                richTextBox1.Text += "其他排序XXXX111\n";
                return;
            }

            lv.Clear();

            //設置列名稱, for dir
            lv.Columns.Add("資料夾", lv_dir_cw0, HorizontalAlignment.Left);

            int len = fileinfos.Count;
            for (int i = 0; i < len; i++)
            {
                string foldername = fileinfos[i].filepath;

                ListViewItem i1 = new ListViewItem(foldername);
                i1.UseItemStyleForSubItems = false;

                lv.Items.Add(i1);
            }
        }

        // 匯出檔名
        void show_file_info_file(List<MyFileInfo> fileinfos, int sort_item, bool sort_type, ListView lv)
        {
            //sort_type  // false : ASCENDING, true : DESCENDING

            //排序 由小到大
            //fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });

            //排序 由大到小  在return的地方多個負號
            //fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });

            lv.Items.Clear();

            richTextBox1.Text += "aaaa item = " + sort_item.ToString() + "\n";

            if (sort_item == -1)
            {
                richTextBox1.Text += "無排序\n";
            }
            else if (sort_item == 0)
            {
                richTextBox1.Text += "依檔名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filename.CompareTo(y.filename); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filename.CompareTo(y.filename); });
                }
            }
            else if (sort_item == 1)
            {
                richTextBox1.Text += "依檔案大小排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });
                }
            }
            else if (sort_item == 2)
            {
                richTextBox1.Text += "依副檔名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.fileextension.CompareTo(y.fileextension); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.fileextension.CompareTo(y.fileextension); });
                }
            }
            else if (sort_item == 3)
            {
                richTextBox1.Text += "依資料夾排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filepath.CompareTo(y.filepath); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filepath.CompareTo(y.filepath); });
                }
            }
            else
            {
                richTextBox1.Text += "其他排序XXXX222\n";
                return;
            }

            lv.Clear();

            //設置列名稱, for file
            lv.Columns.Add("檔名", lv_file_cw0, HorizontalAlignment.Left);
            lv.Columns.Add("大小", lv_file_cw1, HorizontalAlignment.Left);
            lv.Columns.Add("副檔名", lv_file_cw2, HorizontalAlignment.Left);
            lv.Columns.Add("資料夾", lv_file_cw3, HorizontalAlignment.Left);

            int len = fileinfos.Count;
            for (int i = 0; i < len; i++)
            {
                string filename = fileinfos[i].filename;
                string foldername = fileinfos[i].filepath;
                string ext = fileinfos[i].fileextension.Trim().Replace(".", "");
                long file_size = fileinfos[i].filesize;
                int w = fileinfos[i].video_width;
                int h = fileinfos[i].video_height;
                int f = fileinfos[i].video_fps;
                int d = fileinfos[i].video_duration;

                ListViewItem i1 = new ListViewItem(fileinfos[i].filename);
                i1.UseItemStyleForSubItems = false;
                ListViewItem.ListViewSubItem sub_i1a = new ListViewItem.ListViewSubItem();
                ListViewItem.ListViewSubItem sub_i1b = new ListViewItem.ListViewSubItem();
                ListViewItem.ListViewSubItem sub_i1c = new ListViewItem.ListViewSubItem();

                sub_i1a.Text = ByteConversionTBGBMBKB(Convert.ToInt64(fileinfos[i].filesize));
                i1.SubItems.Add(sub_i1a);

                sub_i1a.ForeColor = Color.Blue;
                sub_i1a.Font = new Font("Times New Roman", 10, FontStyle.Bold);

                sub_i1b.Text = ext;
                i1.SubItems.Add(sub_i1b);

                sub_i1c.Text = fileinfos[i].filepath;
                i1.SubItems.Add(sub_i1c);

                lv.Items.Add(i1);
            }
        }

        // 找影片檔
        void show_file_info_video(List<MyFileInfo> fileinfos, int sort_item, bool sort_type, ListView lv)
        {
            //sort_type  // false : ASCENDING, true : DESCENDING

            //排序 由小到大
            //fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });

            //排序 由大到小  在return的地方多個負號
            //fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });

            lv.Items.Clear();

            if (sort_item == -1)
            {
                richTextBox1.Text += "無排序\n";
            }
            else if (sort_item == 0)
            {
                richTextBox1.Text += "依檔名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filename.CompareTo(y.filename); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filename.CompareTo(y.filename); });
                }
            }
            else if (sort_item == 1)
            {
                richTextBox1.Text += "依簡名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.shortfilename.CompareTo(y.shortfilename); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.shortfilename.CompareTo(y.shortfilename); });
                }
            }
            else if (sort_item == 2)
            {
                richTextBox1.Text += "依檔案系列排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.seriesname.CompareTo(y.seriesname); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.seriesname.CompareTo(y.seriesname); });
                }
            }
            else if (sort_item == 3)
            {
                richTextBox1.Text += "依檔案大小排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });
                }
            }
            else if (sort_item == 4)
            {
                richTextBox1.Text += "依格式排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.video_height.CompareTo(y.video_height); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.video_height.CompareTo(y.video_height); });
                }
            }
            else if (sort_item == 5)
            {
                richTextBox1.Text += "依資料夾排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filepath.CompareTo(y.filepath); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filepath.CompareTo(y.filepath); });
                }
            }
            else
            {
                richTextBox1.Text += "其他排序XXXX333\n";
                return;
            }

            lv.Clear();

            //設置列名稱, for video
            lv.Columns.Add("檔名", lv_video_cw0, HorizontalAlignment.Left);
            lv.Columns.Add("簡名", lv_video_cw1, HorizontalAlignment.Left);
            lv.Columns.Add("系列", lv_video_cw2, HorizontalAlignment.Left);
            lv.Columns.Add("大小", lv_video_cw3, HorizontalAlignment.Left);
            lv.Columns.Add("格式", lv_video_cw4, HorizontalAlignment.Left);
            lv.Columns.Add("資料夾", lv_video_cw5, HorizontalAlignment.Left);

            int len = fileinfos.Count;
            for (int i = 0; i < len; i++)
            {
                string filename = fileinfos[i].filename;
                string foldername = fileinfos[i].filepath;
                //string ext = "AAAA";
                long file_size = fileinfos[i].filesize;
                int w = fileinfos[i].video_width;
                int h = fileinfos[i].video_height;
                int f = fileinfos[i].video_fps;
                int d = fileinfos[i].video_duration;

                ListViewItem i1 = new ListViewItem(fileinfos[i].filename);
                i1.UseItemStyleForSubItems = false;
                ListViewItem.ListViewSubItem sub_i1a = new ListViewItem.ListViewSubItem();
                ListViewItem.ListViewSubItem sub_i1b = new ListViewItem.ListViewSubItem();
                ListViewItem.ListViewSubItem sub_i1c = new ListViewItem.ListViewSubItem();
                ListViewItem.ListViewSubItem sub_i1d = new ListViewItem.ListViewSubItem();
                ListViewItem.ListViewSubItem sub_i1e = new ListViewItem.ListViewSubItem();

                //debug
                //搜尋優優檔
                string seriesname = get_seriesname(fileinfos[i].filename);
                if (seriesname != "")
                {
                    i1.ForeColor = Color.Red;
                }

                sub_i1a.Text = fileinfos[i].shortfilename;
                i1.SubItems.Add(sub_i1a);

                sub_i1b.Text = fileinfos[i].seriesname;
                i1.SubItems.Add(sub_i1b);

                sub_i1c.Text = ByteConversionTBGBMBKB(Convert.ToInt64(fileinfos[i].filesize));
                i1.SubItems.Add(sub_i1c);

                sub_i1c.ForeColor = Color.Blue;
                sub_i1c.Font = new Font("Times New Roman", 10, FontStyle.Bold);

                string text = w.ToString() + "×" + h.ToString();
                sub_i1d.Text = text;
                i1.SubItems.Add(sub_i1d);

                sub_i1e.Text = fileinfos[i].filepath;
                i1.SubItems.Add(sub_i1e);

                lv.Items.Add(i1);
            }
        }

        // 匯出自動修改資料夾名
        void show_file_info_rename_dir(List<MyFileInfo> fileinfos, int sort_item, bool sort_type, ListView lv)
        {
            //sort_type  // false : ASCENDING, true : DESCENDING

            //排序 由小到大
            //fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });

            //排序 由大到小  在return的地方多個負號
            //fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });

            lv.Items.Clear();

            richTextBox1.Text += "aaaa item = " + sort_item.ToString() + "\n";

            if (sort_item == -1)
            {
                richTextBox1.Text += "無排序\n";
            }
            else if (sort_item == 0)
            {
                richTextBox1.Text += "依舊資料夾名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filename.CompareTo(y.filename); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filename.CompareTo(y.filename); });
                }
            }
            else if (sort_item == 1)
            {
                richTextBox1.Text += "依新資料夾名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });
                }
            }
            else
            {
                richTextBox1.Text += "其他排序XXXX222\n";
                return;
            }

            lv.Clear();

            //設置列名稱, for 自動修改資料夾名
            lv.Columns.Add("舊資料夾名", lv_rename_dir_cw0, HorizontalAlignment.Left);
            lv.Columns.Add("新資料夾名", lv_rename_dir_cw1, HorizontalAlignment.Left);

            int len = fileinfos.Count;
            for (int i = 0; i < len; i++)
            {
                string name_old = fileinfos[i].name_old;
                string name_new = fileinfos[i].name_new;

                ListViewItem i1 = new ListViewItem(name_old);
                i1.UseItemStyleForSubItems = false;
                ListViewItem.ListViewSubItem sub_i1a = new ListViewItem.ListViewSubItem();

                sub_i1a.Text = name_new;
                i1.SubItems.Add(sub_i1a);

                lv.Items.Add(i1);
            }
        }

        // 匯出自動修改檔名
        void show_file_info_rename_file(List<MyFileInfo> fileinfos, int sort_item, bool sort_type, ListView lv)
        {
            //sort_type  // false : ASCENDING, true : DESCENDING

            //排序 由小到大
            //fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });

            //排序 由大到小  在return的地方多個負號
            //fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });

            lv.Items.Clear();

            richTextBox1.Text += "aaaa item = " + sort_item.ToString() + "\n";

            if (sort_item == -1)
            {
                richTextBox1.Text += "無排序\n";
            }
            else if (sort_item == 0)
            {
                richTextBox1.Text += "依舊檔名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filename.CompareTo(y.filename); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filename.CompareTo(y.filename); });
                }
            }
            else if (sort_item == 1)
            {
                richTextBox1.Text += "依新檔名排序, ";

                if (sort_type == false)
                {
                    richTextBox1.Text += "升冪\n";
                    //排序 由小到大, 升冪
                    fileinfos.Sort((x, y) => { return x.filesize.CompareTo(y.filesize); });
                }
                else
                {
                    richTextBox1.Text += "降冪\n";
                    //排序 由大到小, 降冪, 在return的地方多個負號
                    fileinfos.Sort((x, y) => { return -x.filesize.CompareTo(y.filesize); });
                }
            }
            else
            {
                richTextBox1.Text += "其他排序XXXX222\n";
                return;
            }

            lv.Clear();

            //設置列名稱, for 自動修改檔案名
            lv.Columns.Add("舊檔名", lv_rename_file_cw0, HorizontalAlignment.Left);
            lv.Columns.Add("新檔名", lv_rename_file_cw1, HorizontalAlignment.Left);

            int len = fileinfos.Count;
            for (int i = 0; i < len; i++)
            {
                string name_old = fileinfos[i].name_old;
                string name_new = fileinfos[i].name_new;

                ListViewItem i1 = new ListViewItem(name_old);
                i1.UseItemStyleForSubItems = false;
                ListViewItem.ListViewSubItem sub_i1a = new ListViewItem.ListViewSubItem();

                sub_i1a.Text = name_new;
                i1.SubItems.Add(sub_i1a);

                lv.Items.Add(i1);
            }
        }

        //------------------------------------------------------------  # 60個
        //------------------------------------------------------------  # 60個

        private void listView_dir_MouseClick(object sender, MouseEventArgs e)
        {
            // 找資料夾, 全/空/小
            int idx = listView_dir.SelectedIndices[0];  // 取出選中的第0個
            current_index_listView = idx;

            string foldername = listView_dir.Items[idx].Text;
            richTextBox1.Text += "資料夾:\t" + foldername + "\n";

            DirectoryInfo dinfo = new DirectoryInfo(foldername);
            tb_foldername.Text = dinfo.Name;  //資料夾簡名
            tb_foldername.BackColor = Color.White;
            tb_foldername.Enabled = true;
            tb_filename.Enabled = true;
            tb_foldername_text_old = dinfo.Name;  //資料夾簡名
        }

        private void listView_file_MouseClick(object sender, MouseEventArgs e)
        {
            // 檔案的

            int idx = listView_file.SelectedIndices[0];  // 取出選中的第0個
            current_index_listView = idx;

            /*
            richTextBox1.Text += "檔名:\t" + listView_file.Items[idx].Text + "\n";
            richTextBox1.Text += "大小:\t" + listView_file.Items[idx].SubItems[1].Text + "\n";
            richTextBox1.Text += "格式:\t" + listView_file.Items[idx].SubItems[2].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_file.Items[idx].SubItems[3].Text + "\n";
            string fullname = listView_file.Items[idx].SubItems[3].Text + "\\" + listView_file.Items[idx].Text;
            richTextBox1.Text += "完整路徑:\t" + fullname + "\n";
            */
            string foldername = listView_file.Items[idx].SubItems[3].Text;
            DirectoryInfo dinfo = new DirectoryInfo(foldername);
            tb_foldername.Text = dinfo.Name;  //資料夾簡名
            tb_filename.Text = listView_file.Items[idx].Text;  // 檔案名稱 或許不要副檔名
            tb_foldername.BackColor = Color.White;
            tb_filename.BackColor = Color.White;
            tb_foldername.Enabled = true;
            tb_filename.Enabled = true;
            tb_foldername_text_old = dinfo.Name;  //資料夾簡名
            tb_filename_text_old = listView_file.Items[idx].Text;  // 檔案名稱 或許不要副檔名

            return;

            int selectCount = listView_file.SelectedIndices.Count;  // 總共選擇的個數
            /*
            int selNdx;
            string fullname;

            selNdx = listView_file.SelectedIndices[0];  // 取出選中的第0個

            richTextBox1.Text += "aaa:\t" + listView_file.Items[selNdx].Text + "\n";
            richTextBox1.Text += "bbb:\t" + listView_file.Items[selNdx].SubItems[1].Text + "\n";
            richTextBox1.Text += "ccc:\t" + listView_file.Items[selNdx].SubItems[2].Text + "\n";
            richTextBox1.Text += "ddd:\t" + listView_file.Items[selNdx].SubItems[3].Text + "\n";
            */

            int selNdx;
            string fullname;

            selNdx = listView_file.SelectedIndices[0];  // 取出選中的第0個
            listView_file.Items[selNdx].Selected = true;    //選到的項目
            richTextBox1.Text += "count = " + selectCount.ToString() + "\t";
            richTextBox1.Text += "你選擇了檔名:\t" + listView_file.Items[selNdx].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_file.Items[selNdx].SubItems[1].Text + "\n";

            //搜尋字串模式
            richTextBox1.Text += "aaaa b1你選擇了檔名1:\t" + listView_file.Items[selNdx].SubItems[0].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_file.Items[selNdx].SubItems[1].Text + "\n";
            fullname = listView_file.Items[selNdx].SubItems[1].Text + "\\" + listView_file.Items[selNdx].SubItems[0].Text;

            //if (flag_search_vcs_pattern == 0)
            {
                FileInfo fi = new FileInfo(fullname);

                //richTextBox1.Text += "fullname = " + fullname + ",  ext = " + fi.Extension + "\n";

                if (fi.Extension == ".txt")
                {
                    //Process.Start(text_editor_path, fullname);
                }
                else
                {
                    richTextBox1.Text += "video_player_path = " + video_player_path + "\n";
                    richTextBox1.Text += "fullname = " + fullname + "\n";

                    if (video_player_path == String.Empty)
                    {
                        //Process.Start(fullname); //使用預設程式開啟
                    }
                    else
                    {
                        //Process.Start(video_player_path, fullname);    //指名播放程式開啟
                    }
                }
            }
            //else
            {
                //Process.Start(text_editor_path, fullname);
            }
        }

        private void listView_video_MouseClick(object sender, MouseEventArgs e)
        {
            // 影片的

            int idx = listView_video.SelectedIndices[0];  // 取出選中的第0個
            current_index_listView = idx;

            /*
            richTextBox1.Text += "檔名:\t" + listView_video.Items[idx].Text + "\n";
            richTextBox1.Text += "簡名:\t" + listView_video.Items[idx].SubItems[1].Text + "\n";
            richTextBox1.Text += "系列:\t" + listView_video.Items[idx].SubItems[2].Text + "\n";
            richTextBox1.Text += "大小:\t" + listView_video.Items[idx].SubItems[3].Text + "\n";
            richTextBox1.Text += "格式:\t" + listView_video.Items[idx].SubItems[4].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_video.Items[idx].SubItems[5].Text + "\n";
            string fullname = listView_video.Items[idx].SubItems[5].Text + "\\" + listView_video.Items[idx].Text;
            richTextBox1.Text += "完整路徑:\t" + fullname + "\n";
            */
            string foldername = listView_video.Items[idx].SubItems[5].Text;
            DirectoryInfo dinfo = new DirectoryInfo(foldername);
            tb_foldername.Text = dinfo.Name;  //資料夾簡名
            tb_filename.Text = listView_video.Items[idx].Text;  // 檔案名稱 或許不要副檔名
            tb_foldername.BackColor = Color.White;
            tb_filename.BackColor = Color.White;
            tb_foldername.Enabled = true;
            tb_filename.Enabled = true;
            tb_foldername_text_old = dinfo.Name;  //資料夾簡名
            tb_filename_text_old = listView_video.Items[idx].Text;  // 檔案名稱 或許不要副檔名
            return;
        }

        private void listView_rename_dir_MouseClick(object sender, MouseEventArgs e)
        {
        }

        private void listView_rename_file_MouseClick(object sender, MouseEventArgs e)
        {
        }

        //------------------------------------------------------------  # 60個

        private void listView_dir_MouseDoubleClick(object sender, MouseEventArgs e)
        {
            // 找資料夾, 全/空/小

            richTextBox1.Text += "資料夾模式不支援 MouseDoubleClick\n";
            return;
        }

        private void listView_file_MouseDoubleClick(object sender, MouseEventArgs e)
        {
            //richTextBox1.Text += "檔案模式MouseDoubleClick\n";
            bt_open_with_vcs_python_Click(sender, e);
            return;

            /* TBD
            int idx = listView_file.SelectedIndices[0];  // 取出選中的第0個
            richTextBox1.Text += "檔名:\t" + listView_file.Items[idx].Text + "\n";
            richTextBox1.Text += "簡名:\t" + listView_file.Items[idx].SubItems[1].Text + "\n";
            richTextBox1.Text += "系列:\t" + listView_file.Items[idx].SubItems[2].Text + "\n";
            richTextBox1.Text += "大小:\t" + listView_file.Items[idx].SubItems[3].Text + "\n";
            richTextBox1.Text += "格式:\t" + listView_file.Items[idx].SubItems[4].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_file.Items[idx].SubItems[5].Text + "\n";
            string fullname = listView_file.Items[idx].SubItems[5].Text + "\\" + listView_file.Items[idx].Text;
            richTextBox1.Text += "完整路徑:\t" + fullname + "\n";

            if (File.Exists(fullname) == true)
            {
                play_video_files(fullname);  // 播放
            }
            else
            {
                richTextBox1.Text += "檔案 : " + fullname + " , 不存在\n";
            }
            */

            int selNdx;
            string fullname;
            int selectCount = listView_file.SelectedIndices.Count;  // 總共選擇的個數

            selNdx = listView_file.SelectedIndices[0];  // 取出選中的第0個
            listView_file.Items[selNdx].Selected = true;    //選到的項目
            //richTextBox1.Text += "count = " + selectCount.ToString() + "\t";
            //richTextBox1.Text += "你選擇了檔名:\t" + listView_file.Items[selNdx].Text + "\n";
            //richTextBox1.Text += "資料夾:\t" + listView_file.Items[selNdx].SubItems[1].Text + "\n";

            //搜尋字串模式
            richTextBox1.Text += "aaaa b2你選擇了檔名2:\t" + listView_file.Items[selNdx].SubItems[0].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_file.Items[selNdx].SubItems[1].Text + "\n";
            fullname = listView_file.Items[selNdx].SubItems[1].Text + "\\" + listView_file.Items[selNdx].SubItems[0].Text;

            /*
            if (flag_search_vcs_pattern == 0)
            {
                FileInfo fi = new FileInfo(fullname);

                //richTextBox1.Text += "fullname = " + fullname + ",  ext = " + fi.Extension + "\n";

                if (fi.Extension == ".txt")
                {
                    if (System.IO.File.Exists(text_editor_path) == true)
                    {
                        Process.Start(text_editor_path, fullname);
                    }
                }
                else if (fi.Extension == ".py")
                {
                    if (System.IO.File.Exists(python_editor_path) == true)
                    {
                        Process.Start(python_editor_path, fullname);
                    }
                }
                else
                {
                    richTextBox1.Text += "video_player_path = " + video_player_path + "\n";
                    richTextBox1.Text += "fullname = " + fullname + "\n";

                    if (video_player_path == String.Empty)
                    {
                        Process.Start(fullname); //使用預設程式開啟
                    }
                    else
                    {
                        if (System.IO.File.Exists(video_player_path) == true)
                        {
                            Process.Start(video_player_path, fullname);    //指名播放程式開啟
                        }
                    }
                }
            }
            else
            {
                //richTextBox1.Text += "text_editor_path = " + text_editor_path + "\t" + "fullname = " + fullname + "\n";
                if (System.IO.File.Exists(text_editor_path) == true)
                {
                    Process.Start(text_editor_path, fullname);
                }
                else
                {
                    richTextBox1.Text += "開啟程式不存在\n";
                }
            }
            */
        }

        private void listView_video_MouseDoubleClick(object sender, MouseEventArgs e)
        {
            int idx = listView_video.SelectedIndices[0];  // 取出選中的第0個
            richTextBox1.Text += "檔名:\t" + listView_video.Items[idx].Text + "\n";
            richTextBox1.Text += "簡名:\t" + listView_video.Items[idx].SubItems[1].Text + "\n";
            richTextBox1.Text += "系列:\t" + listView_video.Items[idx].SubItems[2].Text + "\n";
            richTextBox1.Text += "大小:\t" + listView_video.Items[idx].SubItems[3].Text + "\n";
            richTextBox1.Text += "格式:\t" + listView_video.Items[idx].SubItems[4].Text + "\n";
            richTextBox1.Text += "資料夾:\t" + listView_video.Items[idx].SubItems[5].Text + "\n";

            string fullname = listView_video.Items[idx].SubItems[5].Text + "\\" + listView_video.Items[idx].Text;
            richTextBox1.Text += "完整路徑:\t" + fullname + "\n";

            if (File.Exists(fullname) == true)
            {
                play_video_files(fullname);  // 播放
            }
            else
            {
                richTextBox1.Text += "檔案 : " + fullname + " , 不存在\n";
            }
        }

        private void listView_rename_dir_MouseDoubleClick(object sender, MouseEventArgs e)
        {
        }

        private void listView_rename_file_MouseDoubleClick(object sender, MouseEventArgs e)
        {
        }

        //------------------------------------------------------------  # 60個

        bool flag_sort_type0 = false;  // false : ASCENDING, true : DESCENDING
        bool flag_sort_type1 = false;  // false : ASCENDING, true : DESCENDING
        bool flag_sort_type2 = false;  // false : ASCENDING, true : DESCENDING
        bool flag_sort_type3 = false;  // false : ASCENDING, true : DESCENDING
        bool flag_sort_type4 = false;  // false : ASCENDING, true : DESCENDING
        bool flag_sort_type5 = false;  // false : ASCENDING, true : DESCENDING
        private void listView_dir_ColumnClick(object sender, ColumnClickEventArgs e)
        {
            //richTextBox1.Text += "你按了第 " + e.Column.ToString() + " 欄\n";
            //richTextBox1.Text += "aaa : " + listView_dir.Columns[e.Column] + "\n";
            //richTextBox1.Text += "bbb : " + e.Column.ToString() + "\n";

            if (e.Column == 0)  // 資料夾名
            {
                flag_sort_type0 = !flag_sort_type0;
                show_file_info_dir(fileinfos, 0, flag_sort_type0, listView_dir);
            }
            else
            {
                richTextBox1.Text += "XXXXXXX\n";
                return;
            }
        }

        private void listView_file_ColumnClick(object sender, ColumnClickEventArgs e)
        {
            // 匯出檔名
            //richTextBox1.Text += "你按了第 " + e.Column.ToString() + " 欄\n";
            //richTextBox1.Text += "aaa : " + listView_file.Columns[e.Column] + "\n";
            //richTextBox1.Text += "bbb : " + e.Column.ToString() + "\n";

            if (e.Column == 0)  // 檔名
            {
                flag_sort_type0 = !flag_sort_type0;
                show_file_info_file(fileinfos, 0, flag_sort_type0, listView_file);
            }
            else if (e.Column == 1)  // 大小
            {
                flag_sort_type1 = !flag_sort_type1;
                show_file_info_file(fileinfos, 1, flag_sort_type1, listView_file);  // 找檔名, 大小
            }
            else if (e.Column == 2)  // 副檔名
            {
                flag_sort_type2 = !flag_sort_type2;
                show_file_info_file(fileinfos, 2, flag_sort_type2, listView_file);  // 找檔名, 副檔名
            }
            else if (e.Column == 3)  // 資料夾
            {
                flag_sort_type3 = !flag_sort_type3;
                show_file_info_file(fileinfos, 3, flag_sort_type3, listView_file);  // 找檔名, 資料夾
                return;
            }
            else if (e.Column == 4)
            {
                richTextBox1.Text += "XXXXXXX4bb\n";
                return;
            }
            else
            {
                richTextBox1.Text += "XXXXXXX2\n";
                return;
            }
        }

        private void listView_video_ColumnClick(object sender, ColumnClickEventArgs e)
        {
            //richTextBox1.Text += "你按了第 " + e.Column.ToString() + " 欄\n";
            //richTextBox1.Text += "aaa : " + listView_video.Columns[e.Column] + "\n";
            //richTextBox1.Text += "bbb : " + e.Column.ToString() + "\n";

            if (e.Column == 0)  // 檔名
            {
                flag_sort_type0 = !flag_sort_type0;
                show_file_info_video(fileinfos, 0, flag_sort_type0, listView_video);
            }
            else if (e.Column == 1)  // 
            {
                flag_sort_type1 = !flag_sort_type1;
                show_file_info_video(fileinfos, 1, flag_sort_type1, listView_video);  // 找影片檔, 簡名
            }
            else if (e.Column == 2)
            {
                flag_sort_type2 = !flag_sort_type2;
                show_file_info_video(fileinfos, 2, flag_sort_type2, listView_video);  // 找影片檔, 大小
            }
            else if (e.Column == 3)
            {
                flag_sort_type3 = !flag_sort_type3;
                show_file_info_video(fileinfos, 3, flag_sort_type3, listView_video);  // 找影片檔, 格式
            }
            else if (e.Column == 4)
            {
                flag_sort_type4 = !flag_sort_type4;
                show_file_info_video(fileinfos, 4, flag_sort_type4, listView_video);  // 找影片檔, 格式
                return;
            }
            else if (e.Column == 5)
            {
                flag_sort_type5 = !flag_sort_type5;
                show_file_info_video(fileinfos, 5, flag_sort_type5, listView_video);  // 找影片檔, 資料夾
                return;
            }
            else
            {
                richTextBox1.Text += "XXXXXXX2\n";
                return;
            }
        }

        private void listView_rename_dir_ColumnClick(object sender, ColumnClickEventArgs e)
        {
            //richTextBox1.Text += "你按了第 " + e.Column.ToString() + " 欄\n";
            //richTextBox1.Text += "aaa : " + listView_video.Columns[e.Column] + "\n";
            //richTextBox1.Text += "bbb : " + e.Column.ToString() + "\n";
        }

        private void listView_rename_file_ColumnClick(object sender, ColumnClickEventArgs e)
        {
            //richTextBox1.Text += "你按了第 " + e.Column.ToString() + " 欄\n";
            //richTextBox1.Text += "aaa : " + listView_video.Columns[e.Column] + "\n";
            //richTextBox1.Text += "bbb : " + e.Column.ToString() + "\n";
        }

        //------------------------------------------------------------  # 60個
        //------------------------------------------------------------  # 60個

        private void bt_start_files_Click(object sender, EventArgs e)
        {
            if (flag_export_video == false)
            {
                richTextBox1.Text += "只支持播放影片檔\n";
                return;
            }

            int selectCount = listView_video.SelectedIndices.Count;  // 總共選擇的個數
            if (selectCount == 0)
            {
                richTextBox1.Text += "未選取檔案\n";
                return;
            }

            string all_filename = string.Empty;
            for (int i = 0; i < selectCount; i++)
            {
                int idx = listView_video.SelectedIndices[i];  // 取出選中的第i個
                listView_video.Items[idx].Selected = true;  // 選到的項目
                all_filename += " \"" + listView_video.Items[idx].SubItems[5].Text + "\\" + listView_video.Items[idx].Text + "\"";
            }
            play_video_files(all_filename);  // 播放
        }

        private void bt_start_all_files_Click(object sender, EventArgs e)
        {
            if (flag_export_video == false)
            {
                richTextBox1.Text += "只支持播放影片檔\n";
                return;
            }

            //播放全部

            // ListView 全部資料
            int len = listView_video.Items.Count;
            richTextBox1.Text += "共有項目" + len.ToString() + " 個\n";
            string all_filename = string.Empty;
            for (int i = 0; i < len; i++)
            {
                //richTextBox1.Text += listView_video.Items[i].Text + "\n";
                //richTextBox1.Text += listView_video.Items[i].SubItems[0].Text + "\t" + listView_video.Items[i].SubItems[1].Text + "\t" + listView_video.Items[i].SubItems[2].Text + "\n";
                all_filename += " \"" + listView_video.Items[i].SubItems[5].Text + "\\" + listView_video.Items[i].Text + "\"";
            }
            play_video_files(all_filename);  // 播放
        }

        //播放優檔
        private void bt_start_files_good_Click(object sender, EventArgs e)
        {
            if (flag_export_video == false)
            {
                richTextBox1.Text += "只支持播放影片檔\n";
                return;
            }

            string all_filename = string.Empty;

            int len = fileinfos.Count;
            for (int i = 0; i < len; i++)
            {
                string filename = fileinfos[i].filename;
                string foldername = fileinfos[i].filepath;
                //string ext = "AAAA";
                long file_size = fileinfos[i].filesize;
                int w = fileinfos[i].video_width;
                int h = fileinfos[i].video_height;
                int f = fileinfos[i].video_fps;
                int d = fileinfos[i].video_duration;

                //搜尋優優檔
                string seriesname = get_seriesname(fileinfos[i].filename);
                if (seriesname != "")
                {
                    string fullname = fileinfos[i].filepath + "\\" + fileinfos[i].filename;
                    richTextBox1.Text += fullname + "\n";
                    all_filename += " \"" + fullname + "\"";
                }
            }

            if (all_filename != string.Empty)
            {
                play_video_files(all_filename);  // 播放
            }
            else
            {
                richTextBox1.Text += "無優優檔可播放\n";
            }
        }

        private void bt_delete_file_Click(object sender, EventArgs e)
        {
            if (flag_search_text_mode == true)  // 搜尋文字模式
            {
                _cancelRequested = true;
                return;
            }

            if (flag_auto_rename_file_mode == true)  // 自動修正檔名模式
            {
                richTextBox1.Text += "自動修正檔名模式, 不支持\n";
                return;
            }
            else if (flag_auto_rename_dir_mode == true)  // 自動修正資料夾名模式
            {
                richTextBox1.Text += "自動修正資料夾名模式, 不支持\n";
                return;
            }

            string delete_filename = string.Empty;
            int selectCount = listView_dir.SelectedIndices.Count;  // 總共選擇的個數

            if (flag_export_dir == true)  // 找資料夾, 全/空/小
            {
                selectCount = listView_dir.SelectedIndices.Count;  // 總共選擇的個數
            }
            else if (flag_export_file == true)  // 匯出檔名
            {
                selectCount = listView_file.SelectedIndices.Count;  // 總共選擇的個數
            }
            else if (flag_export_video == true)  // 找影片檔
            {
                selectCount = listView_video.SelectedIndices.Count;  // 總共選擇的個數
            }

            for (int i = selectCount - 1; i >= 0; i--)
            {
                if (flag_export_dir == true)  // 找資料夾, 全/空/小
                {
                    richTextBox1.Text += listView_dir.SelectedItems[i].SubItems[0].Text + "\n";

                    string delete_foldername = listView_dir.SelectedItems[i].SubItems[0].Text;

                    //刪除資料夾 (使用資源回收筒)
                    if (Directory.Exists(delete_foldername) == true)
                    {
                        FileSystem.DeleteDirectory(delete_foldername, UIOption.OnlyErrorDialogs, RecycleOption.SendToRecycleBin);
                        richTextBox1.Text += "已將資料夾 : " + delete_foldername + " 移至資源回收筒\n";
                    }
                    else
                    {
                        richTextBox1.Text += "資料夾 : " + delete_foldername + " 不存在\n";
                    }
                }
                else if (flag_export_file == true)  // 匯出檔名
                {
                    delete_filename = listView_file.SelectedItems[i].SubItems[3].Text + "\\" + listView_file.SelectedItems[i].SubItems[0].Text;
                    richTextBox1.Text += delete_filename + "\n";
                    //刪除檔案 (使用資源回收筒)
                    if (File.Exists(delete_filename) == true)
                    {
                        FileSystem.DeleteFile(delete_filename, UIOption.OnlyErrorDialogs, RecycleOption.SendToRecycleBin);
                        richTextBox1.Text += "已將檔案 : " + delete_filename + " 移至資源回收筒\n";
                    }
                    else
                    {
                        richTextBox1.Text += "檔案 : " + delete_filename + " 不存在\n";
                    }
                }
                else if (flag_export_video == true)  // 找影片檔
                {
                    delete_filename = listView_video.SelectedItems[i].SubItems[5].Text + "\\" + listView_video.SelectedItems[i].SubItems[0].Text;
                    richTextBox1.Text += delete_filename + "\n";
                    //刪除檔案 (使用資源回收筒)
                    if (File.Exists(delete_filename) == true)
                    {
                        FileSystem.DeleteFile(delete_filename, UIOption.OnlyErrorDialogs, RecycleOption.SendToRecycleBin);
                        richTextBox1.Text += "已將檔案 : " + delete_filename + " 移至資源回收筒\n";
                    }
                    else
                    {
                        richTextBox1.Text += "檔案 : " + delete_filename + " 不存在\n";
                    }
                }
                else
                {
                    richTextBox1.Text += "不支持的刪除模式\n";
                    return;
                }

                if (flag_export_dir == true)  // 找資料夾, 全/空/小
                {
                    listView_dir.SelectedItems[i].Remove();
                }
                else if (flag_export_file == true)  // 匯出檔名
                {
                    listView_file.SelectedItems[i].Remove();
                }
                else if (flag_export_video == true)  // 找影片檔
                {
                    listView_video.SelectedItems[i].Remove();
                }
            }
        }

        private void bt_setup_Click(object sender, EventArgs e)
        {
            Form_Setup frm = new Form_Setup();    //實體化 Form_Setup 視窗物件
            frm.StartPosition = FormStartPosition.CenterScreen;      //設定視窗居中顯示
            frm.ShowDialog();   //顯示 frm 視窗
        }

        private void bt_open_dir1_Click(object sender, EventArgs e)
        {
            //folderBrowserDialog1.SelectedPath = Application.StartupPath;    //預設開啟的路徑
            if (folderBrowserDialog1.ShowDialog() == DialogResult.OK)
            {
                tb_foldername1.Text = folderBrowserDialog1.SelectedPath;
                search_foldername = folderBrowserDialog1.SelectedPath;
                tb_foldername1_text_old = search_foldername;
            }
            else
            {
                richTextBox1.Text = "未選取資料夾\n";
            }
        }

        void get_filesize_limit()
        {
            int number = 0;
            bool conversionSuccessful = int.TryParse(tb_limit_min.Text, out number);    //out為必須
            if (conversionSuccessful == true)
            {
                //richTextBox1.Text += "得到int數字： " + number + "\n";
            }
            else
            {
                richTextBox1.Text += "int.TryParse 失敗\n";
            }
            size_limit_min = number;  // 搜尋 資料夾/檔案 的下限

            number = 0;
            conversionSuccessful = int.TryParse(tb_limit_max.Text, out number);    //out為必須
            if (conversionSuccessful == true)
            {
                //richTextBox1.Text += "得到int數字： " + number + "\n";
            }
            else
            {
                richTextBox1.Text += "int.TryParse 失敗\n";
            }
            size_limit_max = number;  // 搜尋 資料夾/檔案 的上限
        }

        void get_export_setting(string foldername)
        {
            string mesg = string.Empty;
            //mesg += "打印匯出條件\t";
            mesg += "資料夾 : " + foldername + "\t";

            if (flag_export_file == true)
            {
                mesg += "匯出檔名\t";
            }

            if (flag_export_video == true)
            {
                mesg += "找影片檔\t";
            }

            if (flag_export_katfile == true)
            {
                mesg += "匯出 Katfile\t";
            }

            if (flag_export_dir == true)  // 找資料夾, 全/空/小
            {
                mesg += "找資料夾, 全/空/小\\t\t";

                if (flag_search_folders_all == true)  // 找最底層 全資料夾
                {
                    mesg += "找最底層 全資料夾\t";
                }
                if (flag_search_folders_empty == true)  // 找最底層 空資料夾
                {
                    mesg += "找最底層 空資料夾\t";
                }
                if (flag_search_folders_small == true)  // 找最底層 小資料夾
                {
                    mesg += "找最底層 小資料夾\t";
                }
            }
            //this.Text = mesg;
            richTextBox1.Text += mesg + "\n";

            get_filesize_limit();
        }

        private volatile bool _cancelRequested = false;

        void do_my_export(string foldername, Button btn)
        {
            _cancelRequested = false;

            do_my_export_really(foldername, btn);
        }

        void do_my_export_really(string foldername, Button btn)
        {
            get_export_setting(foldername);

            if (Directory.Exists(foldername) == false)     //確認資料夾是否存在
            {
                richTextBox1.Text += "搜尋資料夾 : " + foldername + ", 不存在\n";
                return;
            }

            //開始計時
            Stopwatch stopwatch = new Stopwatch();
            stopwatch.Start();
            this.BackColor = Color.Pink;
            lb_search_result1.Text = "";
            lb_search_result2.Text = "";
            Application.DoEvents();

            total_size = 0;
            total_files = 0;

            folder_total = 0;  // 最底層 全 資料夾 個數
            folder_empty = 0;  // 最底層 空 資料夾 個數
            folder_small = 0;  // 最底層 小 資料夾 個數

            fileinfos.Clear();
            folderinfos.Clear();  // TBD

            if (cb_search_this_folder.Checked == true)
            {
                do_my_export0(foldername);
            }
            else
            {
                int len = listBox1.Items.Count;
                for (int i = 0; i < len; i++)
                {
                    richTextBox1.Text += "取得 : " + listBox1.Items[i] + "\n";
                    do_my_export0(listBox1.Items[i].ToString());
                }
            }

            string export_filename = "tmp_export_filename.txt";
            File.AppendAllText(export_filename, DateTime.Now + "\n");  // 把字串附加到檔案尾端
            File.AppendAllText(export_filename, message);

            if (total_files > 0)
            {
                richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

                if (cb_search_this_folder.Checked == true)
                {
                    richTextBox1.Text += "位置:\t" + foldername + "\n";
                }
                else
                {
                    int len = listBox1.Items.Count;
                    for (int i = 0; i < len; i++)
                    {
                        richTextBox1.Text += "位置:\t" + listBox1.Items[i] + "\n";
                    }
                }
                richTextBox1.Text += "包含:\t" + total_files.ToString() + " 個檔案\n";
                richTextBox1.Text += "大小:\t" + ByteConversionTBGBMBKB(Convert.ToInt64(total_size)) + " (" + total_size.ToString() + " 拜)\n";
                richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
            }

            lb_search_result1.Text = total_files.ToString() + " / " + ByteConversionTBGBMBKB(Convert.ToInt64(total_size));

            stopwatch.Stop();
            richTextBox1.Text += "總時間: " + stopwatch.ElapsedMilliseconds.ToString() + " 毫秒\n";
            richTextBox1.Text += "總時間: " + ((float)stopwatch.ElapsedMilliseconds / 1000).ToString("F2") + " 秒\n";
            if (stopwatch.ElapsedMilliseconds >= 1000)
            {
                lb_search_result2.Text = TimeConversion((Int64)(stopwatch.ElapsedMilliseconds / 1000));
            }
            else
            {
                lb_search_result2.Text = stopwatch.ElapsedMilliseconds.ToString() + " 毫秒";
            }

            this.BackColor = SystemColors.Control;  // 設定為系統預設顏色

            if (flag_search_folders_all == true)  // 找最底層 資料夾
            {
                richTextBox1.Text += "共找到全資料夾 : " + folder_total.ToString() + " 個\n";
            }
            if (flag_search_folders_empty == true)  // 找最底層 空資料夾
            {
                richTextBox1.Text += "共找到空資料夾 : " + folder_empty.ToString() + " 個\n";
            }
            if (flag_search_folders_small == true)  // 找最底層 小資料夾
            {
                richTextBox1.Text += "共找到小資料夾 : " + folder_small.ToString() + " 個\n";
            }

            //------------------------------------------------------------  # 60個

            do_compare();

            //------------------------------------------------------------  # 60個

            if (cb_save_info.Checked == true)  // 儲存檔案
            {
                cb_save_info.Checked = false;
            }
        }

        void do_my_export0(string foldername)
        {
            message = string.Empty;
            ProcessDirectory(foldername);
            richTextBox1.Text += message;  // 印出結果
        }

        void do_compare()
        {
            listView_dir.Items.Clear();
            listView_file.Items.Clear();
            listView_video.Items.Clear();
            listView_rename_dir.Items.Clear();
            listView_rename_file.Items.Clear();

            fileinfos_match.Clear();

            int len = 0;

            if ((flag_search_files_same0 == true) || (flag_search_files_same1 == true) || (flag_search_files_same2 == true) || (flag_search_files_same3 == true))
            {
                //比較
                len = fileinfos.Count;
                richTextBox1.Text += "共有 : " + len.ToString() + " 筆資料\n";
                if (len < 2)
                {
                    richTextBox1.Text += "至少需要2筆資料\n";
                    return;
                }

                if (flag_search_files_same0 == true)
                {
                    richTextBox1.Text += "比較 完整檔名\n";
                }
                if (flag_search_files_same1 == true)
                {
                    //影片的才有比較模糊檔名
                    if (flag_export_video == true)  // 找影片檔
                    {
                        richTextBox1.Text += "比較 模糊檔名\n";
                    }
                    else
                    {
                        richTextBox1.Text += "影片檔才能比較 模糊檔名\n";
                    }
                }
                if (flag_search_files_same2 == true)
                {
                    richTextBox1.Text += "比較 完整容量\n";
                }
                if (flag_search_files_same3 == true)
                {
                    richTextBox1.Text += "比較 模糊容量, 上下1MB以內\n";
                }

                if (flag_search_files_same0 == true)  // 找相同檔案, 完整檔名
                {
                    for (int i = 0; i < len; i++)
                    {
                        for (int j = i + 1; j < len; j++)
                        {
                            if (fileinfos[i].filename == fileinfos[j].filename)
                            {
                                // case 1 : 比較完整檔名
                                richTextBox1.Text += "找到完整檔名\n";
                                richTextBox1.Text += "A1 : " + fileinfos[i].filename + "\n";
                                richTextBox1.Text += "A2 : " + fileinfos[j].filename + "\n";
                                fileinfos_match.Add(fileinfos[i]);
                                fileinfos_match.Add(fileinfos[j]);
                            }
                        }
                    }
                }

                //影片的才有比較模糊檔名
                if (flag_export_video == true)  // 找影片檔
                {
                    if (flag_search_files_same1 == true)  // 找相同檔案, 模糊檔名
                    {
                        for (int i = 0; i < len; i++)
                        {
                            for (int j = i + 1; j < len; j++)
                            {
                                // case 2 : 比較模糊檔名
                                if (fileinfos[i].shortfilename == fileinfos[j].shortfilename)
                                {
                                    richTextBox1.Text += "找到模糊檔名\n";
                                    richTextBox1.Text += "B1 : " + fileinfos[i].shortfilename + "\n";
                                    richTextBox1.Text += "B2 : " + fileinfos[j].shortfilename + "\n";
                                    fileinfos_match.Add(fileinfos[i]);
                                    fileinfos_match.Add(fileinfos[j]);
                                }
                            }
                        }
                    }
                }

                if (flag_search_files_same2 == true)  // 找相同檔案, 完整容量
                {
                    for (int i = 0; i < len; i++)
                    {
                        for (int j = i + 1; j < len; j++)
                        {
                            // case 3 : 比較檔案大小, 完整容量
                            if (fileinfos[i].filesize == fileinfos[j].filesize)
                            {
                                richTextBox1.Text += "找到相同檔案大小 完整容量\n";
                                richTextBox1.Text += "C1 : " + fileinfos[i].filename + "\t" + fileinfos[i].filesize + "\n";
                                richTextBox1.Text += "C2 : " + fileinfos[j].filename + "\t" + fileinfos[j].filesize + "\n";
                                fileinfos_match.Add(fileinfos[i]);
                                fileinfos_match.Add(fileinfos[j]);
                            }
                        }
                    }
                }

                if (flag_search_files_same3 == true)  // 找相同檔案, 模糊容量
                {
                    for (int i = 0; i < len; i++)
                    {
                        for (int j = i + 1; j < len; j++)
                        {
                            // case 4 : 比較檔案大小, 模糊容量
                            if ((fileinfos[i].filesize < (fileinfos[j].filesize + 1 * 1024 * 1024)) && (fileinfos[i].filesize > (fileinfos[j].filesize - 1 * 1024 * 1024)))
                            {
                                richTextBox1.Text += "找到相同檔案大小 模糊容量\n";
                                richTextBox1.Text += "D1 : " + fileinfos[i].filesize + "\n";
                                richTextBox1.Text += "D2 : " + fileinfos[j].filesize + "\n";
                                fileinfos_match.Add(fileinfos[i]);
                                fileinfos_match.Add(fileinfos[j]);
                            }
                        }
                    }
                }

                len = fileinfos_match.Count;
                if (len == 0)
                {
                    richTextBox1.Text += "無資料b\n";
                }
                else
                {
                    richTextBox1.Text += "找到 " + len.ToString() + " 筆資料\n";

                    if (flag_export_dir == true)  // 找資料夾, 全/空/小
                    {
                        show_file_info_dir(fileinfos_match, -1, false, listView_dir);
                    }
                    else if (flag_export_file == true)  // 匯出檔名
                    {
                        show_file_info_file(fileinfos_match, -1, false, listView_file);
                    }
                    else if (flag_export_video == true)  // 找影片檔
                    {
                        show_file_info_video(fileinfos_match, -1, false, listView_video);
                    }
                }

                richTextBox1.Text += "完成\n";
            }
            else
            {
                richTextBox1.Text += "無比較\n";
                len = fileinfos.Count;
                if (len == 0)
                {
                    //richTextBox1.Text += "無資料a\n";
                }
                else
                {
                    richTextBox1.Text += "找到 " + len.ToString() + " 筆資料\n";
                    lb_search_result1.Text = "找到 " + len.ToString() + " 筆資料";

                    if (flag_export_dir == true)  // 找資料夾, 全/空/小
                    {
                        show_file_info_dir(fileinfos, -1, false, listView_dir);
                    }
                    else if ((flag_export_file == true) || (flag_export_katfile == true) || (flag_search_text_mode == true))  // 匯出檔名 或 Katfile 或 搜尋文字模式
                    {
                        show_file_info_file(fileinfos, -1, false, listView_file);
                    }
                    else if (flag_auto_rename_file_mode == true)  // 自動修正檔名模式
                    {
                        show_file_info_rename_file(fileinfos, -1, false, listView_rename_file);
                    }
                    else if (flag_auto_rename_dir_mode == true)  // 自動修正資料夾名模式
                    {
                        show_file_info_rename_dir(fileinfos, -1, false, listView_rename_dir);
                    }
                    else if (flag_export_video == true)  // 找影片檔
                    {
                        show_file_info_video(fileinfos, -1, false, listView_video);
                    }
                }
            }
        }

        //------------------------------------------------------------  # 60個
        //------------------------------------------------------------  # 60個
        //------------------------------------------------------------  # 60個

        void get_DirectoryInfo(string foldername)
        {
            DirectoryInfo dinfo = new DirectoryInfo(foldername);
            get_DirectoryInfo(dinfo);
        }

        void get_DirectoryInfo(DirectoryInfo di)
        {
            try
            {
                //資料夾資訊
                richTextBox1.Text += "完整路徑：" + di.FullName + "\n";
                richTextBox1.Text += "屬性：" + di.Attributes + "\n";
                richTextBox1.Text += "存在與否：" + di.Exists + "\n";
                richTextBox1.Text += "資料夾名稱：" + di.Extension + "\n";
                richTextBox1.Text += "資料夾簡名：" + di.Name + "\n";
                richTextBox1.Text += "資料夾名稱：" + di.Parent + "\n";
                richTextBox1.Text += "上上層目錄 : " + di.Parent.Parent + "\n";
                richTextBox1.Text += "上上層目錄的全目錄 : " + di.Parent.Parent.FullName + "\n";
                richTextBox1.Text += "根資料夾：" + di.Root + "\n";
                richTextBox1.Text += "資料夾內資料夾數目：" + di.GetDirectories().Length + "\n";
                richTextBox1.Text += "資料夾內檔案數目：" + di.GetFiles().Length + "\n";
                richTextBox1.Text += "建立時間 : " + di.CreationTime + "\n";
                richTextBox1.Text += "建立時間 : " + di.LastAccessTime.ToString() + "\n";

                if (di.GetDirectories().Length > 0)
                {
                    richTextBox1.Text += "下一層資料夾：";
                    foreach (DirectoryInfo ddi in di.GetDirectories())
                    {
                        get_DirectoryInfo(ddi);
                    }
                }
                else
                {
                    richTextBox1.Text += "\n";
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine("錯誤: " + ex.Message);
            }
        }

        void get_FileInfo(string filename)
        {
            FileInfo fi = new FileInfo(filename);
            get_FileInfo(fi);
        }

        void get_FileInfo(FileInfo fi)
        {
            richTextBox1.Text += fi.Name + "\t\t" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";

            return;

            if (fi.Exists == false)  // 確認檔案是否存在
            {
                richTextBox1.Text += "檔案不存在\n";
            }
            else
            {
                //由短檔案名取的短資料夾名

                richTextBox1.Text += "檔名：" + fi.Name + "\n";
                richTextBox1.Text += "全檔名：" + fi.FullName + "\n";
                richTextBox1.Text += "副檔名：" + fi.Extension + "\n";
                richTextBox1.Text += "檔案大小：" + fi.Length.ToString() + "\n";
                richTextBox1.Text += "檔案大小：" + Convert.ToDouble(fi.Length / 1024).ToString() + " KB\n";
                richTextBox1.Text += "檔案大小：" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                richTextBox1.Text += "資料夾1：" + fi.Directory + "\n";
                richTextBox1.Text += "資料夾2：" + fi.Directory.Parent + "\n";
                richTextBox1.Text += "資料夾3：" + fi.DirectoryName + "\n";
                richTextBox1.Text += "建立時間1：" + fi.CreationTime.ToString() + "\n";
                richTextBox1.Text += "建立時間2：" + fi.CreationTimeUtc.ToString() + "\n";
                richTextBox1.Text += "CreationTime : " + fi.CreationTime + "\n";
                richTextBox1.Text += "CreationTimeUtc : " + fi.CreationTimeUtc + "\n";
                richTextBox1.Text += "最近修改時間：" + fi.LastWriteTime.ToString() + "\n";
                richTextBox1.Text += "最近修改時間：" + fi.LastWriteTime.ToShortDateString() + "\n";
                richTextBox1.Text += "最近修改時間：" + fi.LastWriteTimeUtc.ToString() + "\n";
                richTextBox1.Text += "存取日期：" + fi.LastAccessTime + "\n";
                richTextBox1.Text += "存取日期：" + fi.LastAccessTimeUtc + "\n";
                richTextBox1.Text += "屬性：" + fi.Attributes + "\n";
                richTextBox1.Text += "唯讀：" + fi.IsReadOnly + "\n";

                string fileSize = (fi.Length / 1024).ToString() + " KB";
                richTextBox1.Text += "fileSize = " + fileSize + "\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void ProcessDirectoryInfo(string foldername)
        {
            //使用 DirectoryInfo 和 FileInfo

            // 不能排序

            DirectoryInfo dinfo = new DirectoryInfo(foldername);

            // 找資料夾, 一層
            DirectoryInfo[] dis = dinfo.GetDirectories();  // 傳回目前目錄的子目錄, 一層
            foreach (DirectoryInfo di in dis)
            {
                // [System Volume Information] 資料夾是一個隱藏的系統資料夾，是「系統還原」工具用來儲存其資訊與還原點的地方。
                if (di.Name != "System Volume Information" && di.Name.Substring(0, 1) != "$")//避開此類folder權限問題
                {
                    ProcessDirectoryInfo(di.FullName);  // 利用遞迴把子資料夾也加進來
                }
            }

            // 找檔案, 一層
            FileInfo[] fis = dinfo.GetFiles();  // 由DI取得FI陣列, 一層檔案資訊
            foreach (FileInfo fi in fis)
            {
                get_FileInfo(fi);
            }
        }

        //------------------------------------------------------------  # 60個

        bool flag_need_katfile_foldername = false;

        //以這個為標準, 使用 Directory.GetDirectories() 和 Directory.GetFiles()
        //在遞迴過程中不斷檢查是否要取消
        private void ProcessDirectory(string foldername)
        {
            if (_cancelRequested == true)
                return;

            //搜尋子目錄內的所有檔案   一層
            //使用 Directory.GetDirectories() 和 Directory.GetFiles()

            try
            {
                // 找資料夾, 一層
                string[] dirs = Directory.GetDirectories(foldername);  // 取得指定目錄中子目錄的名稱, 一層
                Array.Sort(dirs);  // 排序
                foreach (string dir in dirs)
                {
                    if (_cancelRequested == true)
                        return;

                    try
                    {
                        // 資料夾
                        ProcessDirectory(dir);
                    }
                    catch (UnauthorizedAccessException)
                    {
                        Console.WriteLine("無法存取: " + dir);
                    }
                }
            }
            catch (Exception ex)
            {
                Console.WriteLine("錯誤: " + ex.Message);
            }

            DirectoryInfo dinfo = new DirectoryInfo(foldername);
            flag_need_katfile_foldername = true;
            foldername_old = foldername;

            // 找檔案, 一層
            string[] filenames = Directory.GetFiles(foldername);  // 取得指定目錄中檔案的名稱
            Array.Sort(filenames);  // 排序
            folder_files = 0;
            folder_size = 0;
            foreach (string filename in filenames)
            {
                if (_cancelRequested == true)
                {
                    return;
                }

                // 檔案
                ProcessFile(filename);
            }

            if (flag_auto_rename_dir_mode == true)  // 自動修正資料夾名模式
            {
                DirectoryInfo d = new DirectoryInfo(foldername);
                folder_folders = Directory.GetDirectories(d.FullName).Length;  // 取得指定目錄中子目錄的名稱, 一層
                //richTextBox1.Text += "有 " + folder_folders.ToString() + " 個資料夾\n";

                if (folder_folders == 0)  // 最底層資料夾 //全/空/小
                {
                    DirectoryInfo di = new DirectoryInfo(foldername);
                    // di.Name;  //資料夾簡名

                    string filename_old = di.Name;
                    string filename_new = string.Empty;

                    filename_new = get_new_filename(filename_old);  //取得 shortname
                    if (filename_new == filename_old)
                    {
                        if (cb_show_all.Checked == false)
                        {
                            //richTextBox1.Text += "無修改\n";
                            return;
                        }
                    }

                    string name_old = di.Name;
                    string name_new = filename_new;
                    fileinfos.Add(new MyFileInfo(name_old, name_new));
                    total_files++;
                    folder_files++;

                    //------------------------------------------------------------  # 60個

                    if (cb_auto_rename.Checked == true)  // 自動改名
                    {
                        richTextBox1.Text += "舊資料夾名 : " + filename_old + "\n";
                        richTextBox1.Text += "新資料夾名 : " + filename_new + "\n";

                        string foldername_old2 = Directory.GetParent(foldername_old) + "\\" + filename_old;
                        string foldername_new2 = Directory.GetParent(foldername_old) + "\\" + filename_new;
                        richTextBox1.Text += "foldername_old:\t" + foldername_old2 + "\n";
                        richTextBox1.Text += "foldername_new:\t" + foldername_new2 + "\n";

                        do_rename_dir(foldername_old2, foldername_new2);  // 資料夾改名
                    }
                }
            }

            if (flag_export_dir == true)  // 找資料夾, 全/空/小
            {
                DirectoryInfo d = new DirectoryInfo(foldername);
                folder_folders = Directory.GetDirectories(d.FullName).Length;  // 取得指定目錄中子目錄的名稱, 一層
                //richTextBox1.Text += "有 " + folder_folders.ToString() + " 個資料夾\n";

                if (folder_folders == 0)  // 最底層資料夾 //全/空/小
                {
                    if (flag_search_folders_all == true)  // 找最底層 全 資料夾
                    {
                        // 找最底層 全 資料夾
                        richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
                        richTextBox1.Text += "找到最底層 全 資料夾 : " + d.FullName + ", 內有 " + folder_files.ToString() + " 個檔案\n";
                        richTextBox1.Text += "資料夾大小:\t" + ByteConversionTBGBMBKB(Convert.ToInt64(folder_size)) + " (" + folder_size.ToString() + " 拜)\n";

                        int w = 1920;
                        int h = 1080;
                        int fps = 30;
                        string n = "aaaa";
                        string sn = "bbbb";  //取得 shortname
                        string ss = "cccc";  //取得 seriesname
                        string p = d.FullName;
                        string e = "AAAA";
                        long s = 123;
                        int dd = 456;
                        fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, dd));

                        folder_total++;  // 最底層 全 資料夾 個數
                    }
                    else  // 最底層資料夾 // 空/小
                    {
                        if (folder_files == 0)
                        {
                            if (flag_search_folders_empty == true)  // 找最底層 空資料夾
                            {
                                richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
                                richTextBox1.Text += "找到最底層 空 資料夾 : " + d.FullName + ", 內 無 檔案\n";

                                int w = 1920;
                                int h = 1080;
                                int fps = 30;
                                string n = "aaaa";
                                string sn = "bbbb";  //取得 shortname
                                string ss = "cccc";  //取得 seriesname
                                string p = d.FullName;
                                string e = "AAAA";
                                long s = 123;
                                int dd = 456;
                                fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, dd));

                                folder_empty++;  // 最底層 空 資料夾 個數
                            }
                        }
                        else
                        {
                            if (flag_search_folders_small == true)  // 找最底層 小資料夾
                            {
                                // 搜尋 資料夾/檔案 的上限
                                if (folder_size < size_limit_max * 1024 * 1024)
                                {
                                    richTextBox1.Text += "找到最底層 小 資料夾 : " + d.FullName + ", 內有 " + folder_files.ToString() + " 個檔案\n";
                                    richTextBox1.Text += "資料夾大小:\t" + ByteConversionTBGBMBKB(Convert.ToInt64(folder_size)) + " (" + folder_size.ToString() + " 拜)\n";
                                    richTextBox1.Text += message;  // 印出結果

                                    int w = 1920;
                                    int h = 1080;
                                    int fps = 30;
                                    string n = "aaaa";
                                    string sn = "bbbb";  //取得 shortname
                                    string ss = "cccc";  //取得 seriesname
                                    string p = d.FullName;
                                    string e = "AAAA";
                                    long s = 123;
                                    int dd = 456;
                                    fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, dd));

                                    folder_small++;  // 最底層 小 資料夾 個數
                                }
                            }
                            else
                            {
                                //XXXXX
                            }
                        }
                    }
                }
            }
        }

        private void ProcessFile(string filename)
        {
            if (_cancelRequested == true)
                return;

            if (cb_search_option1.Checked == true)
            {
                if (fileinfos.Count >= 30)
                {
                    if (flag_show_30_message == false)
                    {
                        flag_show_30_message = true;
                        richTextBox1.Text += "滿30結束\n";
                    }
                    return;
                }
            }

            FileInfo fi = new FileInfo(filename);

            if (check_file_condition(fi) == false)
            {
                return;
            }

            if (flag_export_file == true)  // 匯出檔名
            {
                message += "\t" + fi.Name + "\t\t" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                //message += "\t" + fi.Name + "\n";

                int w = 1920;
                int h = 1080;
                int fps = 30;
                string n = fi.Name;
                string sn = "bbbb";  //取得 shortname
                string ss = "cccc";  //取得 seriesname
                string p = fi.Directory.ToString();
                string e = fi.Extension;
                long s = fi.Length;
                int dd = 456;
                fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, dd));
                total_files++;
                total_size += fi.Length;
                folder_files++;
                folder_size += fi.Length;
            }
            else if (flag_export_video == true)  // 搜尋影片檔, 搜尋小影片檔<720, 特大影片檔>1080
            {
                //sugar使用有問題
                //filename = @"D:\_git\vcs\_1.data\______test_files1\_video\鹿港.mp4";

                //取得影片檔案資訊
                MediaInfoNET.MediaFile f = new MediaInfoNET.MediaFile(filename);
                if (f.InfoAvailable == true)
                {
                    if (f.Video.Count > 0)
                    {
                        int w = f.Video[0].Width;
                        int h = f.Video[0].Height;
                        int fps = (int)f.Video[0].FrameRate;

                        //搜尋大影片檔, >1080p 的
                        if (cb_search_big_files.Checked == true)
                        {
                            if (h <= 1080)
                            {
                                return;
                            }
                        }

                        //搜尋小影片檔, < 720p 的
                        if (cb_search_small_files.Checked == true)
                        {
                            if (h >= 1080)
                            {
                                return;
                            }
                        }

                        //搜尋優優檔
                        if (cb_search_good_files.Checked == true)
                        {
                            string seriesname = get_seriesname(fi.Name);
                            if (seriesname == "")
                            {
                                return;
                            }
                        }

                        //短檔名    大小  格式       資料夾
                        //xxxx.mp4  4.8GB 1920X1080  AAAA/BBB/CCC
                        //richTextBox1.Text += "影片名稱: " + fi.Name + "\t\t" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                        //richTextBox1.Text += "影片長度: " + f.General.DurationString + "\n";
                        //richTextBox1.Text += "影片長度: " + f.General.DurationMillis + " 毫秒\n";
                        //richTextBox1.Text += "FrameCount: " + f.FrameCount.ToString() + "\n";
                        //richTextBox1.Text += "FPS: " + fps.ToString() + "\n";
                        //richTextBox1.Text += "time : " + ((int)(f.FrameCount / f.Video[0].FrameRate)).ToString() + " 秒\n";
                        //richTextBox1.Text += "輸入大小: " + w.ToString() + " × " + h.ToString() + "\n";

                        string n = fi.Name;
                        string sn = get_shortname(n);  //取得 shortname
                        string ss = get_seriesname(n);
                        string p = fi.Directory.ToString();
                        string e = fi.Extension;
                        long s = fi.Length;
                        int d = (int)(f.General.DurationMillis / 1000);

                        fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, d));

                        total_files++;
                        total_size += fi.Length;
                        folder_files++;
                        folder_size += fi.Length;

                        //message += fi.Name + "\t\t" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                    }
                }
            }
            else if (flag_export_katfile == true)  //匯出Katfile壓縮檔檔案資料
            {
                if ((fi.Extension.ToLower() == ".rar") || (fi.Extension.ToLower() == ".zip"))
                {
                    if (flag_need_katfile_foldername == true)
                    {
                        flag_need_katfile_foldername = false;
                        DirectoryInfo dinfo = new DirectoryInfo(foldername_old);
                        message += "------------------------------------------------------------\n";  // 60個
                        message += "資料夾 : " + dinfo.Name + "\n";
                        message += "------------------------------\n";  // 30個
                    }
                    //message += "資料夾：" + fi.Directory + "\n";
                    message += "\t" + string.Format("{0,-30}{1,10}", fi.Name, ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length))) + "\n";

                    //message += fi.Name + "\n";
                    //message += "副檔名：" + fi.Extension + "\n";
                    //message += "檔案大小：" + fi.Length.ToString() + "\n";
                    //message += "建立時間1：" + fi.CreationTime.ToString() + "\n";
                    //message += "建立時間2：" + fi.CreationTimeUtc.ToString() + "\n";
                    //message += "最近寫入時間：" + fi.LastWriteTime.ToString() + "\n";
                    //message += "檔案: " + filename + "\n";
                    //message += "------------------------------\n";  // 30個
                    total_files++;
                    total_size += fi.Length;
                    folder_files++;
                    folder_size += fi.Length;

                    int w = 1920;
                    int h = 1080;
                    int fps = 30;
                    string n = fi.Name;
                    string sn = "bbbb";  //取得 shortname
                    string ss = "cccc";  //取得 seriesname
                    string p = fi.Directory.ToString();
                    string e = fi.Extension;
                    long s = fi.Length;
                    int dd = 456;
                    fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, dd));

                    return;
                }
            }
            else if (flag_export_dir == true)  // 找資料夾, 全/空/小, 需要知道資料夾內的檔案狀況
            {
                folder_files++;
                folder_size += fi.Length;
            }
            else if (flag_search_text_mode == true)
            {
                //richTextBox1.Text += fi.Name + "\t" + fi.Length.ToString() + "\n";
                //richTextBox1.Text += fi.FullName + "\t\t" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                //result_str += fi.Name + "\t" + fi.Length.ToString() + "\n";

                bool res;
                string pattern = string.Empty;// = "Form1.cs";

                if (search_mode == SEARCH_MODE_VCS)
                    pattern = ".cs";
                else if (search_mode == SEARCH_MODE_PYTHON)
                    pattern = "py";
                else
                    pattern = ".cs";

                res = fi.FullName.ToLower().Replace(" ", "").EndsWith(pattern.ToLower());

                if (res == false)   //vcs加搜尋txt檔案
                {
                    if (search_mode == SEARCH_MODE_VCS)  // vcs 加搜尋 .txt
                    {
                        res = fi.FullName.ToLower().Replace(" ", "").Contains("____txt");
                    }
                }

                if (res == true)
                {
                    //result_str += "aaaa : " + fi.FullName + "\n";

                    if (search_mode == SEARCH_MODE_VCS) //有一些vcs檔案 要跳開 (先改成小寫名)
                    {
                        if (fi.FullName.ToLower().Replace(" ", "").Contains("program.cs"))
                        {
                            res = false;
                            return;
                        }
                        else if (fi.FullName.ToLower().Replace(" ", "").Contains(".designer.cs"))
                        {
                            res = false;
                            return;
                        }
                        else if (fi.FullName.ToLower().Replace(" ", "").Contains("assemblyinfo.cs"))
                        {
                            res = false;
                            return;
                        }
                        else if (fi.FullName.ToLower().Replace(" ", "").Contains("csproj"))
                        {
                            res = false;
                            return;
                        }
                    }

                    //result_str += fi.FullName + "\n";
                    StreamReader sr = new StreamReader(fi.FullName, Encoding.UTF8);

                    int flag_pattern_match = 0;
                    int i = 0;
                    String line;

                    //寫法一
                    while (!sr.EndOfStream)
                    {               // 每次讀取一行，直到檔尾
                        i++;
                        line = sr.ReadLine();            // 讀取文字到 line 變數
                        res = line.ToLower().Replace(" ", "").Contains(tb_search_pattern.Text.ToLower().Replace(" ", ""));
                        if (res == true)
                        {
                            //result_str += "第" + i.ToString() + "行： " + line + "\n";
                            result_str += line + "\n";
                            flag_pattern_match = 1;
                        }
                    }
                    if (flag_pattern_match == 1)
                    {
                        result_str += "上面搜尋到的資料在檔案\t" + fi.FullName + "\n\n";

                        int w = 1920;
                        int h = 1080;
                        int fps = 30;
                        string n = fi.Name;
                        string sn = "bbbb";  //取得 shortname
                        string ss = "cccc";  //取得 seriesname
                        string p = fi.Directory.ToString();
                        string e = fi.Extension;
                        long s = fi.Length;
                        int dd = 456;
                        fileinfos.Add(new MyFileInfo(n, sn, ss, p, e, s, w, h, fps, dd));
                    }
                    sr.Close();
                }
                else
                {
                    return;
                }
            }
            else if (flag_auto_rename_file_mode == true)  // 自動修正檔名模式
            {
                //只要改名影片檔 .mp4 .avi .mkv .wmv
                bool res1 = fi.Name.ToLower().Replace(" ", "").Contains(".mp4");
                bool res2 = fi.Name.ToLower().Replace(" ", "").Contains(".avi");
                bool res3 = fi.Name.ToLower().Replace(" ", "").Contains(".mkv");
                bool res4 = fi.Name.ToLower().Replace(" ", "").Contains(".wmv");
                if ((res1 == false) && (res2 == false) && (res3 == false) && (res4 == false))
                {
                    return;
                }

                //message += "\t" + fi.Name + "\t\t" + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                //message += "\t" + fi.Name + "\n";

                string filename_old = fi.Name;
                string filename_new = string.Empty;

                filename_new = get_new_filename(filename_old);  //取得 shortname
                if (filename_new == filename_old)
                {
                    if (cb_show_all.Checked == false)
                    {
                        //richTextBox1.Text += "無修改\n";
                        return;
                    }
                }

                string name_old = fi.Name;
                string name_new = filename_new;
                fileinfos.Add(new MyFileInfo(name_old, name_new));
                total_files++;
                total_size += fi.Length;
                folder_files++;
                folder_size += fi.Length;

                //------------------------------------------------------------  # 60個

                if (cb_auto_rename.Checked == true)  // 自動改名
                {
                    filename_old = fi.Directory + "\\" + filename_old;
                    filename_new = fi.Directory + "\\" + filename_new;
                    richTextBox1.Text += "filename_old:\t" + filename_old + "\n";
                    richTextBox1.Text += "filename_new:\t" + filename_new + "\n";
                    do_rename_file(filename_old, filename_new);  // 檔案改名
                }
            }

            if (cb_search_option1.Checked == true)
            {
                if (fileinfos.Count >= 30)
                {
                    if (flag_show_30_message == false)
                    {
                        flag_show_30_message = true;
                        richTextBox1.Text += "滿30結束\n";
                    }
                    return;
                }
            }
        }

        // 資料夾改名
        void do_rename_dir(string foldername_old, string foldername_new)
        {
            if (Directory.Exists(foldername_old) == true)  // 確認 foldername_old 是否存在
            {
                //移動資料夾，從 foldername_old 移動到 foldername_new
                if (Directory.Exists(foldername_new) == false)  // 確認 foldername_new 是否存在
                {
                    Directory.Move(foldername_old, foldername_new);  // 資料夾重新命名
                    richTextBox1.Text += "已移動資料夾: " + foldername_old + " 到 " + foldername_new + "\n";
                }
                else
                {
                    richTextBox1.Text += "資料夾: " + foldername_new + " 已存在，無法移動\n";
                }
            }
            else
            {
                richTextBox1.Text += "資料夾: " + foldername_old + " 不存在，無法移動，可能已被改過資料夾名\n";
            }
        }

        // 檔案改名
        void do_rename_file(string filename_old, string filename_new)
        {
            if (File.Exists(filename_old) == true)  // 確認 filename_old 是否存在
            {
                //移動檔案，從 filename_old 移動到 filename_new
                if (File.Exists(filename_new) == false)  // 確認 filename_new 是否存在
                {
                    File.Move(filename_old, filename_new);  // 檔案重新命名
                    richTextBox1.Text += "已移動檔案: " + filename_old + " 到 " + filename_new + "\n";
                }
                else
                {
                    richTextBox1.Text += "檔案: " + filename_new + " 已存在，無法移動\n";
                }
            }
            else
            {
                richTextBox1.Text += "檔案: " + filename_old + " 不存在，無法移動，可能已被改過檔名\n";
            }
        }

        //------------------------------------------------------------  # 60個

        void get_MediaInfo(string filename)
        {
            MediaInfoNET.MediaFile f = new MediaInfoNET.MediaFile(filename);

            if (f.InfoAvailable == true)
            {
                richTextBox1.Text += "有MediaInfo資料, 全部資料:\n" + f.Info_Text + "\n\n";

                richTextBox1.Text += "  影片長度: " + f.General.DurationString + "\n";
                richTextBox1.Text += "  FileSize: " + f.FileSize.ToString() + "\n";
                richTextBox1.Text += "  Extension: " + f.Extension + "\n";

                // f.Video.Count

                int w = 0;
                int h = 0;

                if (f.Video.Count > 0)
                {
                    w = f.Video[0].Width;
                    h = f.Video[0].Height;
                    richTextBox1.Text += "  輸入大小: " + w.ToString() + " × " + h.ToString() + "(" + ((double)w / (double)h).ToString("N2", CultureInfo.InvariantCulture) + ":1)" + "\n";
                    richTextBox1.Text += "  FPS: " + f.Video[0].FrameRate.ToString() + "\n";
                    richTextBox1.Text += string.Format("{0,5} X {1,5}{2,5}{3,10}",
                        w.ToString(), h.ToString(), f.Video[0].FrameRate.ToString(), f.General.DurationString) + "\n";
                }

                richTextBox1.Text += "有MediaInfo資料, 分項資料:\n";
                richTextBox1.Text += "File : " + f.File + "\n";
                richTextBox1.Text += "Name : " + f.Name + "\n";
                richTextBox1.Text += "Title : " + f.Title + "\n";
                richTextBox1.Text += "FileSize : " + f.FileSize.ToString() + " Bytes\n";
                richTextBox1.Text += "FrameCount : " + f.FrameCount.ToString() + "\n";
                richTextBox1.Text += "StreamCount : " + f.StreamCount.ToString() + "\n";
                richTextBox1.Text += "ParentFolder : " + f.ParentFolder + "\n";
                richTextBox1.Text += "Extension : " + f.Extension + "\n";
                richTextBox1.Text += "Description : \n" + f.Description + "\n";
                richTextBox1.Text += "Capacity : " + f.Text.Capacity.ToString() + "\n";

                //General
                richTextBox1.Text += "Format : " + f.General.Format + "\n";
                richTextBox1.Text += "Bitrate : " + f.General.Bitrate.ToString() + "\n";
                richTextBox1.Text += "CodecID : " + f.General.CodecID + "\n";
                richTextBox1.Text += "Description : " + f.General.Description + "\n";
                richTextBox1.Text += "DurationMillis : " + f.General.DurationMillis.ToString() + "\n";
                richTextBox1.Text += "DurationString : " + f.General.DurationString + "\n";
                richTextBox1.Text += "DurationStringAccurate : " + f.General.DurationStringAccurate + "\n";
                richTextBox1.Text += "Extension : " + f.General.Extension + "\n";
                richTextBox1.Text += "Format : " + f.General.Format + "\n";
                richTextBox1.Text += "FormatID : " + f.General.FormatID + "\n";
                richTextBox1.Text += "ID : " + f.General.ID.ToString() + "\n";
                richTextBox1.Text += "StreamSize : " + f.General.StreamSize.ToString() + "\n";
                richTextBox1.Text += "StreamType : " + f.General.StreamType + "\n";

                richTextBox1.Text += "\n";
                richTextBox1.Text += "Audio Count: " + f.Audio.Count.ToString() + "\n";
                richTextBox1.Text += "Video Count: " + f.Video.Count.ToString() + "\n";
                richTextBox1.Text += "\n";

                if (f.Audio.Count > 0)
                {
                    richTextBox1.Text += "\n";
                    richTextBox1.Text += "Audio ---------------------------------" + "\n";
                    richTextBox1.Text += "\n";
                    richTextBox1.Text += "Format : " + f.Audio[0].Format + "\n";
                    richTextBox1.Text += "Bitrate : " + f.Audio[0].Bitrate.ToString() + "\n";
                    richTextBox1.Text += "Channels : " + f.Audio[0].Channels.ToString() + "\n";
                    richTextBox1.Text += "Sampling : " + f.Audio[0].SamplingRate.ToString() + "\n";

                    richTextBox1.Text += "\n";
                    richTextBox1.Text += "[音訊資訊]\n";
                    richTextBox1.Text += "  音訊編碼: " + f.Audio[0].Format + "\n";
                    richTextBox1.Text += "  取樣率: " + f.Audio[0].SamplingRate.ToString() + "\n";
                    richTextBox1.Text += "  聲道數: " + f.Audio[0].Channels.ToString() + "\n";
                    richTextBox1.Text += "  Bitrate: " + f.Audio[0].Bitrate.ToString() + " kbps\n";

                    /*
                    richTextBox1.Text += "CodecID : " + f.Audio[0].CodecID + "\n";
                    richTextBox1.Text += "Description : " + f.Audio[0].Description + "\n";
                    richTextBox1.Text += "DurationString : " + f.Audio[0].DurationString + "\n";
                    richTextBox1.Text += "Format : " + f.Audio[0].Format + "\n";
                    richTextBox1.Text += "FormatID : " + f.Audio[0].FormatID + "\n";
                    richTextBox1.Text += "ID : " + f.Audio[0].ID + "\n";
                    richTextBox1.Text += "MPlayerID : " + f.Audio[0].MPlayerID + "\n";
                    richTextBox1.Text += "StreamSize : " + f.Audio[0].StreamSize + "\n";
                    richTextBox1.Text += "StreamType : " + f.Audio[0].StreamType + "\n";
                    */
                }
                else
                {
                    richTextBox1.Text += "\n無MediaInfo Audio資料\n";
                }

                if (f.Video.Count > 0)
                {
                    richTextBox1.Text += "\n";
                    richTextBox1.Text += "Video ---------------------------------" + "\n";
                    richTextBox1.Text += "\n";
                    richTextBox1.Text += "Format : " + f.Video[0].Format + "\n";
                    richTextBox1.Text += "Bit rate : " + f.Video[0].Bitrate.ToString() + "\n";
                    richTextBox1.Text += "Frame rate : " + f.Video[0].FrameRate.ToString() + "\n";
                    richTextBox1.Text += "Frame size : " + f.Video[0].FrameSize.ToString() + "\n";

                    richTextBox1.Text += "\n";
                    w = f.Video[0].Width;
                    h = f.Video[0].Height;

                    richTextBox1.Text += "[視訊資訊]\n";
                    richTextBox1.Text += "  視訊編碼: " + f.Video[0].Format + "\n";
                    richTextBox1.Text += "  輸入格式: " + f.Video[0].Format + "\n";
                    richTextBox1.Text += "  輸入大小: " + w.ToString() + " × " + h.ToString() + "(" + ((double)w / (double)h).ToString("N2", CultureInfo.InvariantCulture) + ":1)" + "\n";
                    richTextBox1.Text += "  FPS: " + f.Video[0].FrameRate.ToString() + "\n";
                    richTextBox1.Text += "  Bitrate: " + f.Video[0].Bitrate.ToString() + " kbps\n";

                    /*
                    richTextBox1.Text += "Format : " + f.General.Format.ToString() + "\n";
                    richTextBox1.Text += "W : " + f.Video[0].Width.ToString() + "\n";
                    richTextBox1.Text += "H : " + f.Video[0].Height.ToString() + "\n";
                    richTextBox1.Text += "時間 : " + f.Video[0].DurationString + "\n";

                    richTextBox1.Text += "Description : " + f.Video[0].Description + "\n";
                    richTextBox1.Text += "Format : " + f.Video[0].Format + "\n";
                    richTextBox1.Text += "FrameRate : " + f.Video[0].FrameRate.ToString() + "\n";
                    richTextBox1.Text += "FrameSize : " + f.Video[0].FrameSize.ToString() + "\n";
                    richTextBox1.Text += "MPlayerID : " + f.Video[0].MPlayerID.ToString() + "\n";
                    richTextBox1.Text += "PixelFormat : " + f.Video[0].PixelFormat + "\n";
                    richTextBox1.Text += "Resolution : " + f.Video[0].Resolution.ToString() + "\n";
                    richTextBox1.Text += "StreamSize : " + f.Video[0].StreamSize.ToString() + "\n";
                    richTextBox1.Text += "StreamType : " + f.Video[0].StreamType + "\n";
                    */
                }
                else
                {
                    richTextBox1.Text += "\n無MediaInfo Video資料\n";
                }
            }
            else
            {
                richTextBox1.Text += "非影片, 無MediaInfo資料\n";
            }

            //Info
            if (f.MediaInfo_Available == true)
            {
                richTextBox1.Text += "有MediaInfo資料, 全部資料:\n" + f.MediaInfo_Text + "\n";
            }
            else
            {
                richTextBox1.Text += "無MediaInfo資料\n";
            }
        }

        void play_video_files(string all_filename)
        {
            //richTextBox1.Text += "播放檔案 : " + all_filename + "\n";

            //指定應用程式路徑
            string target = String.Empty;

            //方法一
            //Process.Start(target, "參數");
            //Process.Start(target, all_filename);

            //方法二
            target = video_player_path;
            ProcessStartInfo pInfo = new ProcessStartInfo(target);
            pInfo.Arguments = all_filename;

            /*
            // debug mesg
            richTextBox1.Text += "target : " + target + "\n";
            richTextBox1.Text += "all_filename : " + all_filename + "\n";
            */

            if (video_player_path == String.Empty)
            {
                all_filename = all_filename.Trim().Replace("\"", "");
                Process.Start(all_filename); //使用預設程式開啟, 無法一次播放多個檔案
            }
            else
            {
                Process.Start(video_player_path, all_filename);    //指名播放程式開啟
            }

            /*
            using (Process process = new Process())
            {
                process.StartInfo = pInfo;
                process.Start();
            }
            */
        }

        private void tb_foldername_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;

                if (tb_foldername.Text == tb_foldername_text_old)
                {
                    richTextBox1.Text += "資料夾名相同, 未修改\n";
                    return;
                }

                string foldername_old = string.Empty;
                string foldername_new = string.Empty;
                richTextBox1.Text += current_index_listView.ToString() + "\n";
                if (flag_export_dir == true)  // 找資料夾, 全/空/小
                {
                    foldername_old = listView_dir.Items[current_index_listView].Text;///???
                    foldername_new = Directory.GetParent(foldername_old) + "\\" + tb_foldername.Text;
                    richTextBox1.Text += "11foldername_old:\t" + foldername_old + "\n";
                    richTextBox1.Text += "11foldername_new:\t" + foldername_new + "\n";
                }
                else if (flag_export_file == true)  // 匯出檔名
                {
                    foldername_old = listView_file.Items[current_index_listView].SubItems[3].Text;
                    foldername_new = Directory.GetParent(foldername_old) + "\\" + tb_foldername.Text;
                    richTextBox1.Text += "22foldername_old:\t" + foldername_old + "\n";
                    richTextBox1.Text += "22foldername_new:\t" + foldername_new + "\n";
                }
                else if (flag_export_video == true)  // 找影片檔
                {
                    foldername_old = listView_video.Items[current_index_listView].SubItems[5].Text;
                    foldername_new = Directory.GetParent(foldername_old) + "\\" + tb_foldername.Text;
                    richTextBox1.Text += "33foldername_old:\t" + foldername_old + "\n";
                    richTextBox1.Text += "33foldername_new:\t" + foldername_new + "\n";
                }
                else
                {
                    richTextBox1.Text += "其他不支持資料夾改名模式\n";
                    return;
                }

                do_rename_dir(foldername_old, foldername_new);
                tb_foldername.Enabled = false;
                tb_filename.Enabled = false;
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_foldername.Text = tb_foldername_text_old;  // 恢復
                tb_foldername.BackColor = Color.White;
            }
            else
            {
                e.Handled = false;
            }
        }

        private void tb_filename_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;

                if (tb_filename.Text == tb_filename_text_old)
                {
                    richTextBox1.Text += "檔名相同, 未修改\n";
                    return;
                }

                string filename_old = string.Empty;
                string filename_new = string.Empty;
                richTextBox1.Text += current_index_listView.ToString() + "\n";
                if (flag_export_dir == true)  // 找資料夾, 全/空/小
                {
                    richTextBox1.Text += "資料夾模式, 不支持修改檔名\n";
                    return;
                }
                else if (flag_export_file == true)  // 匯出檔名
                {
                    filename_old = listView_file.Items[current_index_listView].SubItems[3].Text + "\\" + listView_file.Items[current_index_listView].Text;
                    filename_new = listView_file.Items[current_index_listView].SubItems[3].Text + "\\" + tb_filename.Text;
                    richTextBox1.Text += "22filename_old:\t" + filename_old + "\n";
                    richTextBox1.Text += "22filename_new:\t" + filename_new + "\n";
                }
                else if (flag_export_video == true)  // 找影片檔
                {
                    filename_old = listView_video.Items[current_index_listView].SubItems[5].Text + "\\" + listView_video.Items[current_index_listView].Text;
                    filename_new = listView_video.Items[current_index_listView].SubItems[5].Text + "\\" + tb_filename.Text;
                    richTextBox1.Text += "33filename_old:\t" + filename_old + "\n";
                    richTextBox1.Text += "33filename_new:\t" + filename_new + "\n";
                }
                else
                {
                    richTextBox1.Text += "其他不支持檔案改名模式\n";
                    return;
                }

                do_rename_file(filename_old, filename_new);  // 檔案改名
                tb_foldername.Enabled = false;
                tb_filename.Enabled = false;
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_filename.Text = tb_filename_text_old;  // 恢復
                tb_filename.BackColor = Color.White;
            }
            else
            {
                e.Handled = false;
            }
        }

        private void tb_foldername_TextChanged(object sender, EventArgs e)
        {
            if (tb_foldername.Text != tb_foldername_text_old)
            {
                tb_foldername.BackColor = Color.Pink;
            }
            else
            {
                tb_foldername.BackColor = Color.White;
            }
        }

        private void tb_filename_TextChanged(object sender, EventArgs e)
        {
            if (tb_filename.Text != tb_filename_text_old)
            {
                tb_filename.BackColor = Color.Pink;
            }
            else
            {
                tb_filename.BackColor = Color.White;
            }
        }

        private void tb_foldername1_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;

                if (Directory.Exists(tb_foldername1.Text) == true)
                {
                    listBox1.Items.Add(tb_foldername1.Text);
                }
                else
                {
                    richTextBox1.Text += "非資料夾\n";
                    tb_foldername1.Clear();
                }
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_foldername1.Text = tb_foldername1_text_old;  // 恢復
            }
            else
            {
                e.Handled = false;
            }
        }

        private void tb_search_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_search.Text = tb_search_text_old;  // 恢復
            }
            else
            {
                e.Handled = false;
            }
        }

        private void tb_limit_min_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_limit_min.Text = tb_limit_min_text_old;  // 恢復
            }
            else
            {
                e.Handled = false;
            }

            // 限制textbox只能輸入數字
            if (e.KeyChar.CompareTo('0') < 0 || e.KeyChar.CompareTo('9') > 0) //比較輸入值的範圍是否超出數字
            {
                e.Handled = true;// Handled 為是否鎖住輸入
            }
        }

        private void tb_limit_max_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_limit_max.Text = tb_limit_max_text_old;  // 恢復
            }
            else
            {
                e.Handled = false;
            }

            // 限制textbox只能輸入數字
            if (e.KeyChar.CompareTo('0') < 0 || e.KeyChar.CompareTo('9') > 0) //比較輸入值的範圍是否超出數字
            {
                e.Handled = true;// Handled 為是否鎖住輸入
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_test0_Click(object sender, EventArgs e)
        {

        }

        private void bt_test1_Click(object sender, EventArgs e)
        {
            //fileinfos操作

            //搜尋特定檔名

            string search_pattern = "maron";

            int len = fileinfos.Count;
            if (len < 2)
            {
                richTextBox1.Text += "至少需要2筆資料\n";
                return;
            }

            fileinfos_match.Clear();

            for (int i = 0; i < len; i++)
            {
                if (fileinfos[i].filename.ToLower().Contains(search_pattern.ToLower()) == true)
                {
                    fileinfos_match.Add(fileinfos[i]);
                }
            }

            //------------------------------------------------------------  # 60個

        }

        string get_new_filename(string longname)
        {
            //自動改檔名用, 要嚴謹, 以免誤改檔名

            string shortname = longname;

            //先過濾掉一些字
            string[] remove_word = new string[]
            {
                "taxv.xyz_", "[javdb.com]", "[MILFY]", "027_3xplanet_", "[Thz.la]",
                "9288.pro@", "027_3xplanet_", "hhd800.com@", "489155.com@", "javkok.com@", "489155.com@",
                "jav20s8.com@", "@江南@", "jnty60.app-", "toyouiv.com_", "21bt.net-",
                "[javdb.com]", "dccdom.com@", "bbs2048.org@", "avmans.com",
                "4k688.com@", "335599.xyz", "第一會所新片@SIS001@", "[garea chinan]",
                "gc2048.com@", "[44x.me]", "bbsxv.xyz", "@蜂鳥@fengniao151.vip", "18x78.com_",
                "taxv.xyz", "jav20s8.com@", "kfa55.com@", "deeper.21",
                "【雪光梦想】", "4k2.com@", "104DANDAN", "big2048.com@", "[bbs.yzkof.com]",
                "[88q.me]", "jav4you.", "52JAV.COM", "crv2000.com",
                "javidol.com", "Prestige", "[thzu.cc]", "wowg.", "18x78.com_",
                "(hibino)", "kpkp3.com", "bbyxv.xyz", "aaxv.xyz", "4k2.me@",
                "masex.tv@", "[55h.me]", "[NoDRM]-", "jpfou.com-", "madoubt.com 583985.xyz ",
                "-javgg.net", "[456k.me]", "(uncensored)", "rh2048.com@", "-uncensored", "uncensored",
                "[BT-btt.com]", ".h264", ".xvid", "jnty4588.com-", "jnty4588.com", "77vr.com@",
                "2048.info@", "madoubt.com 952388.xyz ", "~nyap2p.com", "kcf9.com@", "gg5.co@",
                "gg5.co@", "_X1080X", "-nyap2p.comnf.", "_dvd", "[crazecat下载加速器—www.crazecat.com]",
                "_gg5", "QQQQ", "QQQQ", "QQQQ", "jn998.vip-",
                "21bt.net-", "[javx357.com]", "kfa33.com@", "[cctv12306.com]", "@69馆@69av.me-", "@九游娱乐@5jy.cc-", "kfa11.com@",
                "QQQQ", "(麻豆傳媒)", "(杏吧傳媒)", "QQQQ", "QQQQ", "QQQQ",
                "QQQQ", "-nyap2p.com", "(Red Hot Jam)", "(KIRARI)", "QQQQ",
                "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ",
                "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ",
                "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ",

                // 臨時的修正
                // "-FHD", ".FHD", "-fhd", ".fhd", "_GG5", "QQQQ", "QQQQ", "QQQQ",
                // " ", "-", "%", "$", "(", ")"};  //最後再刪除標點符號
                " - 複製", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"  //最後再刪除標點符號
            };

            //重複刪除乾淨
            foreach (string r in remove_word)
            {
                shortname = shortname.Replace(r, "").Trim();
            }
            return shortname;
        }

        string get_shortname(string longname)
        {
            //取得簡名, 比較檔名用, 僅為比較, 可以清掉更多字

            string shortname = longname;

            //一律轉小寫
            shortname = shortname.ToLower();

            //先過濾掉一些字
            string[] remove_word = new string[]
            {
                "taxv.xyz_", "[javdb.com]", "[MILFY]", "027_3xplanet_", "[Thz.la]",
                "9288.pro@", "027_3xplanet_", "hhd800.com@", "489155.com@", "javkok.com@", "489155.com@", "big2048.com@", "[bbs.yzkof.com]",
                "jav20s8.com@", "@江南@", "松島楓", "toyouiv.com_", "桐原エリカ", "(Kirihara Erika)",
                "[javdb.com]", "Abigaile Johnson ", "Heydoug", "heyzo_hd", "DLLAF",
                "bbs2048.org@", "Abigaile Johnson ", "Heydoug", "avmans.com", "_FHD", "FHD",
                "4k688.com@", "僕とかえでの甘～い性活", "松島かえで", "[garea chinan]", "MIG",
                "初剃り", "[44x.me]", "bbsxv.xyz", "@蜂鳥@fengniao151.vip", "18x78.com_",
                "taxv.xyz", "jav20s8.com@", "shimohira", "hikari", "deeper.21",
                "【雪光梦想】", "4k2.com@", "Caribbeancom", "[HD]", "104DANDAN",
                "[88q.me]", "jav4you.", "private", "52JAV.COM", "crv2000.com",
                "javidol.com", "Prestige", "[thzu.cc]", "wowg.", "18x78.com_",
                "(hibino)", "kpkp3.com", "bbyxv.xyz", "aaxv.xyz", "4k2.me@",
                "masex.tv@", "[55h.me]", "[NoDRM]-", "jpfou.com-", "madoubt.com 583985.xyz ",
                "-javgg.net", "[456k.me]", "(uncensored)", "rh2048.com@", "-uncensored", "uncensored",
                "[BT-btt.com]", ".h264", ".xvid", "jnty4588.com", "77vr.com@",
                "2048.info@", "madoubt.com 952388.xyz ", "~nyap2p.com", "kcf9.com@", "gg5.co@",
                "gg5.co@", "H265", "-nyap2p.comnf.", "_dvd", "[crazecat下载加速器—www.crazecat.com]",
                "_gg5", "hd_", "_hd_", "_uncen", "jn998.vip-",
                "-1080p", "(麻豆傳媒)", "(杏吧傳媒)", "_hd.mp4", "_hd.mkv", "_hd.wmv",
                "-nyap2p.com", "(Red Hot Jam)", "(KIRARI)", "dccdom.com@",
                "21bt.net-", "[javx357.com]", "kfa33.com@", "[cctv12306.com]", "@69馆@69av.me-", "@九游娱乐@5jy.cc-", "kfa11.com@",
                "_GG5", "QQQQ", "QQQQ", "QQQQ", "QQQQ",
                "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ",
                "-C.mp4", "_1.mp4", ".mp4", ".wmv", ".avi", ".mkv", ".mov",  // 清除副檔名
                " ", "-", "%", "$", "(", ")"
            };  //最後再刪除標點符號

            //重複刪除乾淨
            foreach (string r in remove_word)
            {
                shortname = shortname.Replace(r.ToLower(), "").Trim();
            }

            //richTextBox1.Text += "new1 =  " + shortname + "\n";

            //後面是7碼的
            string[] series7 = new string[] {
                  "fc2ppv", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
            };

            //後面是6碼的
            string[] series6 = new string[] {
                  "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
            };

            //後面是5碼的
            string[] series5 = new string[] {
                  "hodv", "kin", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
            };

            //後面是4碼的
            string[] series4 = new string[] {
                  "259luxu", "ofje", "nhdtb", "siro", "422ion", "kwbd", "heyzo"
                , "ppt", "583erkr", "525dht", "229scute", "200gana", "300mium", "QQQQ"
                , "hunb", "sprd", "luxu", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
            };

            //後面是3碼的
            string[] series3 = new string[] {
                  "390jac", "534ind", "590mcht", "QQQQ", "joymii.", "474musume", "594prgo"
                , "300ntk", "358with", "384shss", "393otim", "476mla", "491tkwa", "498ddh"
                , "hunta", "318lady", "300ntk", "326hgp", "428suke", "451hhh", "285endx"
                , "dgcemd", "dgcemd", "261ara", "529stcv", "230orec", "300maan", "345simm"
                , "336knb", "435mfcs", "546erofc", "502sei", "483pak", "210ako", "383reiw"
                , "292my", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                //5
                , "dldss", "hmdnv", "kmhrs", "dvdms", "stars", "fcdss", "fsdss"
                , "ftdss", "ptnoz", "dvdes", "svdvd", "nhdta", "start", "mdvhj"
                , "favkh", "mxsps", "dandy", "start", "nhdtc", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"

                //4
                , "sdnm", "ssis", "kire", "iptd", "jufe", "mkmp", "natr"
                , "wanz", "mide", "cawd", "miaa", "pred", "azrd", "rctd"
                , "ksbj", "sdmu", "snis", "ssni", "vagu", "venu", "focs"
                , "mdbk", "vrtm", "mtall", "bacj", "mcsr", "mifd", "mrss"
                , "ngod", "homa", "mdtm", "urkk", "mukc", "venx", "ymdd"
                , "hzgd", "onsg", "mudr", "mvsd", "agav", "cadv", "hnds"
                , "mist", "mxgs", "pppd", "kawd", "ndra", "mudr", "mmkz"
                , "lulu", "ebod", "dvaj", "ipit", "mrhp", "ktra", "sdab"
                , "miad", "midd", "xvsr", "pppe", "ekdv", "dasd", "cemd"
                , "kmhr", "sdde", "shkd", "soav", "cjod", "ktkl", "aege"
                , "mmks", "sqte", "mird", "sdmm", "nacr", "tppn", "pkpd"
                , "hgot", "atid", "cesd", "ktkc", "apns", "fset", "nkkd"
                , "ambi", "kdmi", "aukg", "pcde", "msfh", "fffs", "genm"
                , "akdl", "sama", "iesp", "waaa", "tysf", "avsa", "cpde"
                , "ktkz", "sdmf", "clot", "saba", "dnjr", "hdka", "kuse"
                , "royd", "mimk", "upsm", "sdjs", "cead", "kymi", "dpmi"
                , "eyan", "smcp", "onez", "bobb", "nnpj", "kray", "mdon"
                , "sace", "bijn", "rabs", "sapa", "crpd", "jufd", "misg"
                , "gnab", "docp", "bahp", "cetd", "urlh", "milk", "sksk"
                , "aqsh", "mism", "mond", "sspd", "mogi", "bban", "pfes"
                , "xmom", "zocm", "aqsh", "dtsg", "voss", "zmen", "dfdm"
                , "hawa", "dkwt", "real", "ekdv", "dvaj", "vema", "mgmj"
                , "omhd", "bacn", "ggen", "honb", "piyo", "hjmo", "csct"
                , "ikep", "josi", "oksn", "jjcc", "mmym", "post", "apkh"
                , "sora", "juny", "hbad", "crim", "miae", "mdyd", "mizd"
                , "sgrs", "mbyd", "apak", "apak", "nima", "tikp", "migd"
                , "okad", "oned", "sdmt", "annd", "ipsd", "lhjf", "masd"
                , "mama", "magd", "nass", "mild", "sdms", "onem", "sdmt"
                , "edrg", "myba", "supd", "nsfs", "baam", "tyod", "aldn"
                , "dass", "mlsm", "good", "jrze", "hthd", "iene", "mibd"
                , "sdth", "avop", "mibb", "ofes", "achj", "madv", "snos"
                , "mikr", "mngs", "dsod", "same", "sone", "atya", "atya"
                , "shyn", "acme", "mxnb", "atkd", "mida", "atad", "prtd"
                , "gdrd", "miab", "pppe", "lucy", "mase", "gara", "ntrh"
                , "atkd", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                //3
                , "abp", "jul", "jux", "ipx", "adn", "meyd", "midv"
                , "chn", "abw", "pxh", "ped", "gvh", "gvg", "tek"
                , "vec", "dje", "arm", "roe", "blk", "ecb", "pgd"
                , "mgt", "hmn", "hnd", "rbd", "veo", "bbi", "tki"
                , "fch", "ttd", "rbk", "ipz", "rki", "soe", "crc"
                , "dkd", "ure", "bgn", "adz", "oyc", "raw", "leg"
                , "ebl", "sma", "san", "esk", "bur", "wnz", "man"
                , "dss", "dic", "kyk", "pla", "umd", "abs", "fir"
                , "ddk", "scd", "cmd", "kir", "omt", "xrw", "ktb"
                , "wkd", "sga", "ytr", "dtt", "jbs", "zex", "izm"
                , "bkd", "juy", "juc", "kbi", "jbd", "scg", "oae"
                , "mdb", "tem", "cwp", "aka", "emp", "sky", "smd"
                , "elo", "mek", "evo", "ban", "cwm", "egt", "ezd"
                , "jag", "kaz", "ksd", "mdb", "nsr", "sgv", "fax"
                , "ars", "rct", "bid", "blo", "nwf", "ufd", "vdd"
                , "vis", "wfs", "wif", "yzf", "veq", "abf", "fns"
                , "jur", "kam", "juq", "beb", "har", "ama", "QQQQ"
                , "QQQQ", "QQQQ", "dic", "dtt", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                //2
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ", "QQQQ"
                , "dsam", "toen", "bt", "dllafbd", "QQQQ", "QQQQ", "QQQQ"
                , "xv", "sw", "bf", "sy", "gs", "QQQQ", "QQQQ"
            };

            //richTextBox1.Text += "new2 =  " + shortname + "\n";

            int len = 0;
            int position = -1;

            if (position < 0)
            {
                foreach (string r in series7)   //後面是7碼的
                {
                    position = shortname.IndexOf(r, 0);
                    //if (position > -1)
                    if (position == 0)  // 關鍵字一定要在最前面
                    {
                        len = r.Length;
                        shortname = shortname.Substring(position, len + 7);
                        break;
                    }
                }
            }

            if (position < 0)
            {
                foreach (string r in series6)   //後面是6碼的
                {
                    position = shortname.IndexOf(r, 0);
                    //if (position > -1)
                    if (position == 0)  // 關鍵字一定要在最前面
                    {
                        len = r.Length;
                        shortname = shortname.Substring(position, len + 6);
                        break;
                    }
                }
            }

            if (position < 0)
            {
                foreach (string r in series5)   //後面是5碼的
                {
                    position = shortname.IndexOf(r, 0);
                    //if (position > -1)
                    if (position == 0)  // 關鍵字一定要在最前面
                    {
                        len = r.Length;
                        shortname = shortname.Substring(position, len + 5);
                        break;
                    }
                }
            }

            //richTextBox1.Text += "new3 =  " + shortname + "\n";

            if (position < 0)
            {
                foreach (string r in series4)   //後面是4碼的
                {
                    position = shortname.IndexOf(r, 0);
                    //if (position > -1)
                    if (position == 0)  // 關鍵字一定要在最前面
                    {
                        len = r.Length;
                        shortname = shortname.Substring(position, len + 4);
                        break;
                    }
                }
            }

            //richTextBox1.Text += "new4 =  " + shortname + "\n";

            //找系列名，若有找到，取出此系列名+後3碼，之後的捨棄
            if (position < 0)
            {
                foreach (string r in series3)   //後面是3碼的
                {
                    position = shortname.IndexOf(r, 0);
                    //if (position > -1)
                    if (position == 0)  // 關鍵字一定要在最前面
                    {
                        //richTextBox1.Text += "get : " + r + "\n";
                        //有找到系列名
                        len = r.Length;
                        shortname = shortname.Substring(position, len + 3);
                        break;
                    }
                }
            }

            //richTextBox1.Text += "new5 =  " + shortname + "\n\n";

            if (position < 0)
            {
                string pattern = "dv";
                position = shortname.IndexOf(pattern, 0);
                //if (position > -1)
                if (position == 0)  // 關鍵字一定要在最前面
                {
                    len = pattern.Length;
                    shortname = shortname.Substring(position, len + 4);
                    //break;
                }
            }

            //richTextBox1.Text += "new6 =  " + shortname + "\n\n";
            return shortname;
        }

        //------------------------------------------------------------  # 60個

        string get_seriesname(string longname)
        {
            string seriesname = longname;

            int total_persons = person.GetUpperBound(0) + 1;
            //richTextBox1.Text += "total_persons = " + total_persons.ToString() + "\n";
            for (int i = 0; i < total_persons; i++)
            {
                if (seriesname.ToLower().Contains(person[i, 0]) == true)
                {
                    if (seriesname.ToLower().Contains("mium") == true)
                    {
                        continue;
                    }
                    if (seriesname.ToLower().Contains("juta") == true)
                    {
                        continue;
                    }
                    if (seriesname.ToLower().Contains("emth") == true)
                    {
                        continue;
                    }
                    if (seriesname.ToLower().Contains("mgold") == true)
                    {
                        continue;
                    }
                    if (seriesname.ToLower().Contains("moer") == true)
                    {
                        continue;
                    }
                    if (seriesname.ToLower().Contains("FC2-PPV") == true)
                    {
                        continue;
                    }
                    seriesname = seriesname.Trim().Replace(person[i, 0], person[i, 1]);
                    return person[i, 1];
                }
            }
            return "";
        }

        //------------------------------------------------------------  # 60個

        private void bt_test2_Click(object sender, EventArgs e)
        {
            //優優檔
            string filename = "hhd800.com@300MIUM-1201.mp4";
            filename = "hhd800.com@EMTH-159.mp4";
            string sn = get_shortname(filename);  //取得 shortname
            richTextBox1.Text += "n  : " + filename + "\n";
            richTextBox1.Text += "sn : " + sn + "\n";

            string ss = get_seriesname(filename);  //取得 shortname
            richTextBox1.Text += "n  : " + filename + "\n";
            richTextBox1.Text += "sn : " + ss + "\n";

            // 做一個最簡單的ProcessDirectory-File 只要統計檔案個數就好
            // 這樣看看搜尋速度最快是多少
        }

        //------------------------------------------------------------  # 60個

        private void bt_test3_Click(object sender, EventArgs e)
        {
            //測試顯示時間

            //public string ByteConversionTBGBMBKB(Int64 size)

            Int64 elpased_time = 1234567;
            richTextBox1.Text += ByteConversionTBGBMBKB(Convert.ToInt64(elpased_time)) + "\n";

            elpased_time = 86400 - 1;
            richTextBox1.Text += TimeConversion(elpased_time) + "\n";

            elpased_time = 86400 + 1;
            richTextBox1.Text += TimeConversion(elpased_time) + "\n";

            elpased_time = 3600 + 1;
            richTextBox1.Text += TimeConversion(elpased_time) + "\n";
            elpased_time = 3600 - 1;
            richTextBox1.Text += TimeConversion(elpased_time) + "\n";
        }

        private void bt_test4_Click(object sender, EventArgs e)
        {
            //測試 搜尋檔案內的字串

            //測試 檔名簡中轉正中

            richTextBox1.Text += "listBox_search\n";

            int len = listBox_search.Items.Count;
            for (int i = 0; i < len; i++)
            {
                richTextBox1.Text += "取得 : " + listBox_search.Items[i] + "\n";
            }

            return;

            richTextBox1.Text += "------------------------------\n";  // 30個

            richTextBox1.Text += "預設搜尋路徑 old_search_path\n";

            len = old_search_path.Count;

            richTextBox1.Text += "old_search_path 個數 : " + len.ToString() + "\n";
            for (int i = 0; i < len; i++)
            {
                richTextBox1.Text += "取得 : " + old_search_path[i] + "\n";
            }
        }


        private void bt_test5_Click(object sender, EventArgs e)
        {

        }

        private void bt_test6_Click(object sender, EventArgs e)
        {

        }

        private void bt_test7_Click(object sender, EventArgs e)
        {
            //讀寫 fileinfos

            int len = fileinfos.Count;
            richTextBox1.Text += "共有 : " + len.ToString() + " 筆資料\n";
            for (int i = 0; i < len; i++)
            {
                richTextBox1.Text += fileinfos[i].filename + "\n";
            }

            //寫
            XmlSerializer xs = new XmlSerializer(typeof(List<MyFileInfo>));

            using (StreamWriter sw = new StreamWriter(@"tmp_fileinfos.xml"))
            {
                xs.Serialize(sw, fileinfos);
            }

            //讀
            //XmlSerializer
            xs = new XmlSerializer(typeof(List<MyFileInfo>));

            using (StreamReader sr = new StreamReader(@"tmp_fileinfos.xml"))
            {
                fileinfos = (List<MyFileInfo>)xs.Deserialize(sr);
            }
        }

        private void tb_text_Click(object sender, EventArgs e)
        {
            TextBox tb = sender as TextBox;
            tb.SelectAll();
        }

        //------------------------------------------------------------  # 60個

        //搜尋大影片檔
        private void cb_search_big_files_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_big_files.Checked == true)  // 大
            {
                if (cb_search_small_files.Checked == true)  // 小
                {
                    cb_search_small_files.Checked = false;
                }
                if (cb_search_good_files.Checked == true)  // 優
                {
                    cb_search_good_files.Checked = false;
                }
            }
            flag_search_files_big = cb_search_big_files.Checked;  // 找大檔案
            flag_search_files_small = cb_search_small_files.Checked;  // 找小檔案
            flag_search_files_good = cb_search_good_files.Checked;  // 找優檔案
        }

        //搜尋小影片檔
        private void cb_search_small_files_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_small_files.Checked == true)  // 小
            {
                if (cb_search_big_files.Checked == true)  // 大
                {
                    cb_search_big_files.Checked = false;
                }
                if (cb_search_good_files.Checked == true)  // 優
                {
                    cb_search_good_files.Checked = false;
                }
            }
            flag_search_files_big = cb_search_big_files.Checked;  // 找大檔案
            flag_search_files_small = cb_search_small_files.Checked;  // 找小檔案
            flag_search_files_good = cb_search_good_files.Checked;  // 找優檔案
        }

        //搜尋優影片檔
        private void cb_search_good_files_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_good_files.Checked == true)  // 優 
            {
                if (cb_search_big_files.Checked == true)  // 大
                {
                    cb_search_big_files.Checked = false;
                }
                if (cb_search_small_files.Checked == true)  // 小
                {
                    cb_search_small_files.Checked = false;
                }
            }
            flag_search_files_big = cb_search_big_files.Checked;  // 找大檔案
            flag_search_files_small = cb_search_small_files.Checked;  // 找小檔案
            flag_search_files_good = cb_search_good_files.Checked;  // 找優檔案
        }

        // 找相同檔案, 完整檔名
        private void cb_search_same_files0_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_same_files0.Checked == true)
            {
                if (cb_search_same_files1.Checked == true)
                {
                    cb_search_same_files1.Checked = false;
                }
            }
            flag_search_files_same0 = cb_search_same_files0.Checked;  // 找相同檔案
        }

        // 找相同檔案, 模糊檔名
        private void cb_search_same_files1_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_same_files1.Checked == true)
            {
                if (cb_search_same_files0.Checked == true)
                {
                    cb_search_same_files0.Checked = false;
                }
            }
            flag_search_files_same1 = cb_search_same_files1.Checked;  // 找相同檔案
        }

        // 找相同檔案, 完整容量
        private void cb_search_same_files2_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_same_files2.Checked == true)
            {
                if (cb_search_same_files3.Checked == true)
                {
                    cb_search_same_files3.Checked = false;
                }
            }
            flag_search_files_same2 = cb_search_same_files2.Checked;  // 找相同檔案
        }

        // 找相同檔案, 模糊容量
        private void cb_search_same_files3_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_same_files3.Checked == true)
            {
                if (cb_search_same_files2.Checked == true)
                {
                    cb_search_same_files2.Checked = false;
                }
            }
            flag_search_files_same3 = cb_search_same_files3.Checked;  // 找相同檔案
        }

        //------------------------------------------------------------  # 60個

        private void cb_limit_min_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_limit_min.Checked == true)
            {
                if (cb_limit_max.Checked == true)
                {
                    cb_limit_max.Checked = false;
                }
            }
        }

        private void cb_limit_max_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_limit_max.Checked == true)
            {
                if (cb_limit_min.Checked == true)
                {
                    cb_limit_min.Checked = false;
                }
            }
        }

        //------------------------------------------------------------  # 60個

        //搜尋全資料夾
        private void cb_search_folders_all_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_folders_all.Checked == true)  // 全
            {
                if (cb_search_folders_empty.Checked == true)  // 空
                {
                    cb_search_folders_empty.Checked = false;
                }
                if (cb_search_folders_small.Checked == true)  // 小
                {
                    cb_search_folders_small.Checked = false;
                }
            }
            flag_search_folders_all = cb_search_folders_all.Checked;  // 全
            flag_search_folders_empty = cb_search_folders_empty.Checked;  // 空
            flag_search_folders_small = cb_search_folders_small.Checked;  // 小
        }

        //搜尋空資料夾
        private void cb_search_folders_empty_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_folders_empty.Checked == true)  // 空
            {
                if (cb_search_folders_all.Checked == true)  // 全
                {
                    cb_search_folders_all.Checked = false;
                }
                if (cb_search_folders_small.Checked == true)  // 小
                {
                    cb_search_folders_small.Checked = false;
                }
            }
            flag_search_folders_all = cb_search_folders_all.Checked;  // 全
            flag_search_folders_empty = cb_search_folders_empty.Checked;  // 空
            flag_search_folders_small = cb_search_folders_small.Checked;  // 小
        }

        //搜尋小資料夾
        private void cb_search_folders_small_CheckedChanged(object sender, EventArgs e)
        {
            if (cb_search_folders_small.Checked == true)  // 小
            {
                if (cb_search_folders_all.Checked == true)  // 全
                {
                    cb_search_folders_all.Checked = false;
                }
                if (cb_search_folders_empty.Checked == true)  // 空
                {
                    cb_search_folders_empty.Checked = false;
                }
            }
            flag_search_folders_all = cb_search_folders_all.Checked;  // 全
            flag_search_folders_empty = cb_search_folders_empty.Checked;  // 空
            flag_search_folders_small = cb_search_folders_small.Checked;  // 小
        }

        //------------------------------------------------------------  # 60個

        bool check_file_condition(FileInfo fi)
        {
            if (flag_export_katfile == true)
            {
                return true;
            }

            if (flag_export_dir == true)
            {
                return true;
            }

            //若是搜尋影片檔, 先過濾掉一些狀況
            if (flag_export_video == true)
            {
                //若是影片檔, 一定要大於 10 MB, 搜尋 資料夾/檔案 的下限
                if (fi.Length < 10 * 1024 * 1024)
                {
                    return false;
                }

                // 似乎有些圖片會有影片資訊 先留著
                //若是圖片，直接離開
                if (fi.Name.ToLower().Contains(".jpg") == true)
                {
                    //return false;
                }

                /*
                string[] patterns = { "*.png", "*.bmp", "*.jpg", "*.jpeg", "*.gif" };     //指名搜尋pattern
                foreach (string pattern in patterns)  // 多個搜尋pattern
                {
                }
                */
            }

            // 檢查檔案容量 不可以小於下限
            if (cb_limit_min.Checked == true)
            {
                // 搜尋 資料夾/檔案 的下限
                if (fi.Length < (long)size_limit_min * 1024 * 1024)
                {
                    return false;
                }
            }

            // 檢查檔案容量 不可以大於上限
            if (cb_limit_max.Checked == true)
            {
                // 搜尋 資料夾/檔案 的上限
                if (fi.Length > (long)size_limit_max * 1024 * 1024)
                {
                    return false;
                }
            }

            // 檢查檔名
            if (cb_search_pattern.Checked == true)
            {
                if (fi.Name.Contains(tb_search.Text) == false)
                {
                    return false;
                }
            }
            return true;
        }

        //------------------------------------------------------------  # 60個

        private void bt_export_filename_Click(object sender, EventArgs e)
        {
            flag_export_dir = false;  // 找資料夾, 全/空/小
            flag_export_file = true;  // 匯出檔名
            flag_export_video = false;  // 找影片檔
            flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
            flag_auto_rename_file_mode = false;  // 自動修正檔名模式

            tb_search_text_old = tb_search.Text;
            tb_limit_min_text_old = tb_limit_min.Text;
            tb_limit_max_text_old = tb_limit_max.Text;
            show_item_location_listview();

            search_foldername = tb_foldername1.Text;
            tb_foldername1_text_old = search_foldername;

            do_my_export(search_foldername, bt_export_filename);
        }

        private void bt_export_video_Click(object sender, EventArgs e)
        {
            flag_export_dir = false;  // 找資料夾, 全/空/小
            flag_export_file = false;  // 匯出檔名
            flag_export_video = true;  // 找影片檔
            flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
            flag_auto_rename_file_mode = false;  // 自動修正檔名模式

            tb_search_text_old = tb_search.Text;
            tb_limit_min_text_old = tb_limit_min.Text;
            tb_limit_max_text_old = tb_limit_max.Text;
            show_item_location_listview();

            search_foldername = tb_foldername1.Text;
            tb_foldername1_text_old = search_foldername;

            do_my_export(search_foldername, bt_export_video);
        }

        private void bt_export_foldername_Click(object sender, EventArgs e)
        {
            flag_export_dir = true;  // 找資料夾, 全/空/小
            flag_export_file = false;  // 匯出檔名
            flag_export_video = false;  // 找影片檔
            flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
            flag_auto_rename_file_mode = false;  // 自動修正檔名模式

            tb_search_text_old = tb_search.Text;
            tb_limit_min_text_old = tb_limit_min.Text;
            tb_limit_max_text_old = tb_limit_max.Text;
            show_item_location_listview();

            search_foldername = tb_foldername1.Text;
            tb_foldername1_text_old = search_foldername;

            do_my_export(search_foldername, bt_export_foldername);
        }

        private void bt_export_doc_Click(object sender, EventArgs e)
        {
            flag_export_dir = false;  // 找資料夾, 全/空/小
            flag_export_file = false;  // 匯出檔名
            flag_export_video = false;  // 找影片檔
            flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
            flag_auto_rename_file_mode = false;  // 自動修正檔名模式

            flag_export_katfile = true;  // 匯出Katfile壓縮檔檔案資料 專用
            show_item_location_listview();

            do_my_export(doc_foldername, bt_export_doc);

            flag_export_katfile = false;  // 匯出Katfile壓縮檔檔案資料 專用
        }

        void do_search_pattern()
        {
            //搜尋文字

            if (tb_search_pattern.Text == "")
            {
                richTextBox1.Text += "未輸入搜尋內容\n";
                return;
            }

            richTextBox1.Text += "搜尋 : " + tb_search_pattern.Text + "\n";

            flag_export_dir = false;  // 找資料夾, 全/空/小
            flag_export_file = false;  // 匯出檔名
            flag_export_video = false;  // 找影片檔
            flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
            flag_auto_rename_file_mode = false;  // 自動修正檔名模式

            flag_search_text_mode = true;  // 搜尋文字模式
            tb_search_text_old = tb_search.Text;
            tb_limit_min_text_old = tb_limit_min.Text;
            tb_limit_max_text_old = tb_limit_max.Text;
            show_item_location_listview();

            result_str = string.Empty;

            search_foldername = tb_foldername1.Text;
            tb_foldername1_text_old = search_foldername;

            if (search_mode == SEARCH_MODE_VCS)
            {
                do_my_export(vcs_foldername, bt_search_pattern_vcs);
            }
            else
            {
                do_my_export(python_foldername, bt_search_pattern_python);
            }

            richTextBox1.Text += "結果 : " + result_str + "\n";
        }

        private void bt_search_pattern_vcs_Click(object sender, EventArgs e)
        {
            bt_clear2_Click(sender, e);

            // 搜尋 VCS 關鍵字, 搜尋文字
            bt_search_pattern_vcs.BackgroundImage = null;
            this.BackColor = Color.Pink;
            tb_search_pattern_text_old = tb_search_pattern.Text;

            search_mode = SEARCH_MODE_VCS;
            bt_open_with_vcs_python.BackgroundImage = vcs_DiskDirectoryFile1.Properties.Resources.vcs2;
            flag_show_30_message = false;
            do_search_pattern();

            bt_search_pattern_vcs.BackgroundImage = vcs_DiskDirectoryFile1.Properties.Resources.vcs;
            this.BackColor = SystemColors.Control;  // 設定為系統預設顏色
        }

        private void bt_search_pattern_python_Click(object sender, EventArgs e)
        {
            bt_clear2_Click(sender, e);

            // 搜尋 python 關鍵字, 搜尋文字
            bt_search_pattern_python.BackgroundImage = null;
            this.BackColor = Color.Pink;
            tb_search_pattern_text_old = tb_search_pattern.Text;

            search_mode = SEARCH_MODE_PYTHON;
            bt_open_with_vcs_python.BackgroundImage = vcs_DiskDirectoryFile1.Properties.Resources.python2;
            flag_show_30_message = false;
            do_search_pattern();

            bt_search_pattern_python.BackgroundImage = vcs_DiskDirectoryFile1.Properties.Resources.python;
            this.BackColor = SystemColors.Control;  // 設定為系統預設顏色
        }

        private void bt_open_with_vcs_python_Click(object sender, EventArgs e)
        {
            if (flag_search_text_mode == false)
            {
                richTextBox1.Text += "非vcs/python搜尋模式, 離開\n";
                return;
            }

            if (search_mode == SEARCH_MODE_VCS)
            {
                //執行vcs
                richTextBox1.Text += "用vcs開啟\n";

                result_str = "";
                int selectCount = listView_file.SelectedItems.Count;  // 總共選擇的個數
                if (selectCount > 0)
                {
                    int selNdx = listView_file.SelectedIndices[0];  // 取出選中的第0個

                    richTextBox1.Text += "aaaa b3你選擇了檔名3:\t" + listView_file.Items[selNdx].SubItems[0].Text + "\n";

                    string foldername = listView_file.Items[selNdx].SubItems[3].Text;
                    richTextBox1.Text += "資料夾:\t" + foldername + "\n";

                    string fullname = listView_file.Items[selNdx].SubItems[3].Text + "\\" + listView_file.Items[selNdx].SubItems[0].Text;
                    richTextBox1.Text += "全檔名:\t" + fullname + "\n";

                    richTextBox1.Text += result_str + "\n";

                    //撈出資料夾內特定類型的檔案
                    string searchDirectory = foldername;
                    string searchPattern = "*.csproj";

                    richTextBox1.Text += "撈出資料夾內特定類型的檔案\t單層\tPattern : " + searchPattern + "\n";

                    List<string> filenames = new List<string>();
                    string[] pattern_array = searchPattern.Split(';');

                    // Search.
                    System.IO.SearchOption search_option = System.IO.SearchOption.TopDirectoryOnly;
                    foreach (string pattern in pattern_array)
                    {
                        foreach (string filename in Directory.GetFiles(searchDirectory, pattern, search_option))
                        {
                            if (!filenames.Contains(filename))
                            {
                                filenames.Add(filename);
                            }
                        }
                    }

                    foreach (string filename in filenames)
                    {
                        richTextBox1.Text += "找到 : " + filename + "\n";
                        Process.Start(filename);
                    }
                }
            }
            else if (search_mode == SEARCH_MODE_PYTHON)
            {
                //執行python
                richTextBox1.Text += "用python開啟\n";

                int selectCount = listView_file.SelectedIndices.Count;  // 總共選擇的個數
                /*
                richTextBox1.Text += "你選擇了 : " + selectCount.ToString() + " 個檔案, 分別是\n";
                for (int i = 0; i < selectCount; i++)
                {
                    richTextBox1.Text += listView_file.SelectedItems[i].SubItems[3].Text + "\\" + listView_file.SelectedItems[i].SubItems[0].Text + "\n";
                }
                richTextBox1.Text += "開啟\n";
                */

                int selNdx;
                string all_filename = string.Empty;

                if (selectCount <= 0)  //總共選擇的個數
                {
                    richTextBox1.Text += "無檔案\n";
                    return;
                }
                //richTextBox1.Text += "總共選了 : " + listView_file.SelectedItems.Count.ToString() + " 個檔案，分別是 : \n";
                //for (int i = 0; i < selectCount; i++)
                for (int i = 0; i < listView_file.SelectedItems.Count; i++)
                {
                    selNdx = listView_file.SelectedIndices[i];  // 取出選中的第i個
                    listView_file.Items[selNdx].Selected = true;    //選到的項目
                    //richTextBox1.Text += listView_file.Items[selNdx].Text + "\n";

                    all_filename += " \"" + listView_file.Items[selNdx].SubItems[3].Text + "\\" + listView_file.Items[selNdx].Text + "\"";
                }

                richTextBox1.Text += "all_filename : " + all_filename + "\n";

                string computer_name = Environment.MachineName;  // 電腦名稱

                string prog = @"C:\Users\070601\AppData\Local\Programs\Python\Python311\Lib\idlelib\idle.pyw";

                if (computer_name == "TANGO")
                {
                    prog = @"C:\Program Files\Python312\Lib\idlelib\idle.pyw";
                }

                if (python_editor_path == string.Empty)
                {
                    python_editor_path = prog;
                }

                Process.Start(python_editor_path, all_filename);
            }
        }

        private void bt_open_with_ue_Click(object sender, EventArgs e)
        {
            //flag_function = FUNCTION_SEARCH_TEXT;

            int selectCount = listView_file.SelectedIndices.Count;  // 總共選擇的個數
            richTextBox1.Text += "你選擇了 : " + selectCount.ToString() + " 個檔案, 分別是\n";
            for (int i = 0; i < selectCount; i++)
            {
                richTextBox1.Text += listView_file.SelectedItems[i].SubItems[3].Text + "\\" + listView_file.SelectedItems[i].SubItems[0].Text + "\n";
            }
            richTextBox1.Text += "開啟\n";

            int selNdx;
            string all_filename = string.Empty;

            if (selectCount <= 0)  //總共選擇的個數
            {
                richTextBox1.Text += "無檔案\n";
                return;
            }

            //richTextBox1.Text += "總共選了 : " + listView_file.SelectedItems.Count.ToString() + " 個檔案，分別是 : \n";
            //for (int i = 0; i < selectCount; i++)
            for (int i = 0; i < listView_file.SelectedItems.Count; i++)
            {
                selNdx = listView_file.SelectedIndices[i];  // 取出選中的第i個
                listView_file.Items[selNdx].Selected = true;    //選到的項目
                //richTextBox1.Text += listView_file.Items[selNdx].Text + "\n";

                all_filename += " \"" + listView_file.Items[selNdx].SubItems[3].Text + "\\" + listView_file.Items[selNdx].Text + "\"";
            }

            richTextBox1.Text += "all_filename : " + all_filename + "\n";

            //指定應用程式路徑
            string target = String.Empty;

            //方法一
            //Process.Start(target, "參數");
            //Process.Start(target, all_filename);

            //方法二
            target = text_editor_path;
            if (System.IO.File.Exists(text_editor_path) == true)
            {
                Process.Start(text_editor_path, all_filename);
            }
        }

        private void bt_winmerge_Click(object sender, EventArgs e)
        {
            int selectCount = listView_file.SelectedIndices.Count;  // 總共選擇的個數

            if (selectCount != 2)
            {
                richTextBox1.Text += "必須要選取2個檔案才能比較\n";
                return;
            }

            richTextBox1.Text += "你選擇了 : " + selectCount.ToString() + " 個檔案, 分別是\n";
            for (int i = 0; i < selectCount; i++)
            {
                richTextBox1.Text += listView_file.SelectedItems[i].SubItems[1].Text + "\\" + listView_file.SelectedItems[i].SubItems[0].Text + "\n";
            }

            //int selNdx;
            string all_filename = string.Empty;
            /*
            //richTextBox1.Text += "總共選了 : " + listView_file.SelectedItems.Count.ToString() + " 個檔案，分別是 : \n";
            //for (int i = 0; i < selectCount; i++)
            for (int i = 0; i < listView_file.SelectedItems.Count; i++)
            {
                selNdx = listView_file.SelectedIndices[i];  // 取出選中的第i個
                listView_file.Items[selNdx].Selected = true;    //選到的項目
                //richTextBox1.Text += listView_file.Items[selNdx].Text + "\n";

                if (flag_function == FUNCTION_SEARCH_TEXT)
                {
                    all_filename += " \"" + listView_file.Items[selNdx].SubItems[1].Text + "\\" + listView_file.Items[selNdx].Text + "\"";
                }
                else
                {
                    all_filename += " \"" + listView_file.Items[selNdx].SubItems[3].Text + "\\" + listView_file.Items[selNdx].SubItems[2].Text + "\"";
                }
            }

            richTextBox1.Text += "all_filename : " + all_filename + "\n";

            string prog = @"C:/Program Files (x86)/WinMerge/WinMergeU.exe";

            if (winmerge_path == string.Empty)
            {
                winmerge_path = prog;
            }

            Process.Start(winmerge_path, all_filename);
            */
            return;
        }

        private void bt_open_folder_Click(object sender, EventArgs e)
        {
            //開啟資料夾
            int selectCount = listView_dir.SelectedItems.Count;  // 總共選擇的個數

            if (flag_export_dir == true)  // 找資料夾, 全/空/小
            {
                selectCount = listView_dir.SelectedItems.Count;  // 總共選擇的個數

                if (selectCount > 0)
                {
                    int selNdx = listView_dir.SelectedIndices[0];  // 取出選中的第0個

                    string foldername = listView_dir.Items[selNdx].SubItems[0].Text;
                    richTextBox1.Text += "資料夾:\t" + foldername + "\n";

                    /*
                    //C# 呼叫檔案總管開啟某個資料夾，並讓某個檔案或資料夾呈現反白的樣子
                    string file = @"C:\Windows\explorer.exe";
                    string argument = @"/select, " + foldername;
                    Process.Start(file, argument);
                    */
                    Process.Start(foldername);
                }
            }
            else if ((flag_export_file == true) || (flag_export_katfile == true) || (flag_search_text_mode == true))  // 匯出檔名 或 Katfile 或 搜尋文字模式
            {
                selectCount = listView_file.SelectedItems.Count;  // 總共選擇的個數

                if (selectCount > 0)
                {
                    int selNdx = listView_file.SelectedIndices[0];  // 取出選中的第0個

                    string foldername = listView_file.Items[selNdx].SubItems[3].Text;
                    richTextBox1.Text += "資料夾:\t" + foldername + "\n";

                    /*
                    //C# 呼叫檔案總管開啟某個資料夾，並讓某個檔案或資料夾呈現反白的樣子
                    string file = @"C:\Windows\explorer.exe";
                    string argument = @"/select, " + foldername;
                    Process.Start(file, argument);
                    */
                    Process.Start(foldername);
                }
            }
            else if (flag_auto_rename_file_mode == true)  // 自動修正檔名模式
            {
                richTextBox1.Text += "自動修正檔名模式, 不支持\n";
                return;
            }
            else if (flag_auto_rename_dir_mode == true)  // 自動修正資料夾名模式
            {
                richTextBox1.Text += "自動修正資料夾名模式, 不支持\n";
                return;
            }
            else if (flag_export_video == true)  // 找影片檔
            {
                selectCount = listView_video.SelectedItems.Count;  // 總共選擇的個數

                if (selectCount > 0)
                {
                    int selNdx = listView_video.SelectedIndices[0];  // 取出選中的第0個

                    string foldername = listView_video.Items[selNdx].SubItems[5].Text;
                    richTextBox1.Text += "資料夾:\t" + foldername + "\n";

                    /*
                    //C# 呼叫檔案總管開啟某個資料夾，並讓某個檔案或資料夾呈現反白的樣子
                    string file = @"C:\Windows\explorer.exe";
                    string argument = @"/select, " + foldername;
                    Process.Start(file, argument);
                    */
                    Process.Start(foldername);
                }
            }
        }

        private void bt_copy_rtb_data_Click(object sender, EventArgs e)
        {
            //C# – 複製資料到剪貼簿
            //Clipboard.SetData(DataFormats.Text, richTextBox1.Text + "\n");
            Clipboard.SetDataObject(richTextBox1.Text + "\n");      //建議用此
            richTextBox1.Text += "已複製資料到系統剪貼簿\n";
        }

        private void bt_compare_Click(object sender, EventArgs e)
        {
            do_compare();
        }

        private void bt_add_Click(object sender, EventArgs e)
        {
            if (Directory.Exists(tb_foldername1.Text) == true)
            {
                listBox1.Items.Add(tb_foldername1.Text);
            }
            else
            {
                richTextBox1.Text += "非資料夾\n";
                tb_foldername1.Clear();
            }
        }

        private void bt_remove_Click(object sender, EventArgs e)
        {
            // 移除多選的項目
            // listBox1.Items.Remove(listBox1.SelectedItem);  // 移除項目

            //if (listBox1.SelectedItems.Count > 0)

            while (listBox1.SelectedIndices.Count > 0)
            {
                listBox1.Items.RemoveAt(listBox1.SelectedIndices[0]);  // 取出選中的第0個
            }
        }

        private void bt_remove_all_Click(object sender, EventArgs e)
        {
            listBox1.Items.Clear();
        }

        private void bt_remove2_Click(object sender, EventArgs e)
        {
            while (listBox_search.SelectedIndices.Count > 0)
            {
                listBox_search.Items.RemoveAt(listBox_search.SelectedIndices[0]);  // 取出選中的第0個
            }
        }

        private void bt_remove_all2_Click(object sender, EventArgs e)
        {
            listBox_search.Items.Clear();
        }

        private void listView_video_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;

                int idx = listView_video.SelectedIndices[0];  // 取出選中的第0個
                richTextBox1.Text += "檔名:\t" + listView_video.Items[idx].Text + "\n";
                richTextBox1.Text += "簡名:\t" + listView_video.Items[idx].SubItems[1].Text + "\n";
                richTextBox1.Text += "系列:\t" + listView_video.Items[idx].SubItems[2].Text + "\n";
                richTextBox1.Text += "大小:\t" + listView_video.Items[idx].SubItems[3].Text + "\n";
                richTextBox1.Text += "格式:\t" + listView_video.Items[idx].SubItems[4].Text + "\n";
                richTextBox1.Text += "資料夾:\t" + listView_video.Items[idx].SubItems[5].Text + "\n";
                string fullname = listView_video.Items[idx].SubItems[5].Text + "\\" + listView_video.Items[idx].Text;
                richTextBox1.Text += "完整路徑:\t" + fullname + "\n";

                if (File.Exists(fullname) == true)
                {
                    play_video_files(fullname);  // 播放
                }
                else
                {
                    richTextBox1.Text += "檔案 : " + fullname + " , 不存在\n";
                }
            }
        }

        private void listBox_search_MouseDoubleClick(object sender, MouseEventArgs e)
        {
            tb_search_pattern.Text = listBox_search.SelectedItem.ToString();
        }

        private void tb_search_pattern_KeyPress(object sender, KeyPressEventArgs e)
        {
            if (e.KeyChar == (Char)13)  //收到Enter後, 執行動作
            {
                //Enter
                e.Handled = true;

                listBox_search.Items.Add(tb_search_pattern.Text);
            }
            else if (e.KeyChar == (Char)27)  //撈取ESC
            {
                //ESC
                e.Handled = true;

                tb_search_pattern.Text = tb_search_pattern_text_old;  // 恢復
            }
            else
            {
                e.Handled = false;
            }
        }

        private void bt_replace_Click(object sender, EventArgs e)
        {
            //置換

            Form_Replace frm = new Form_Replace();    //實體化 Form_Replace 視窗物件
            frm.StartPosition = FormStartPosition.CenterScreen;      //設定視窗居中顯示
            frm.ShowDialog();   //顯示 frm 視窗
        }

        private void bt_auto_rename_Click(object sender, EventArgs e)
        {
            //自動修正檔名, 把特殊字刪除

            flag_export_dir = false;  // 找資料夾, 全/空/小
            flag_export_file = false;  // 匯出檔名
            flag_export_video = false;  // 找影片檔

            if (cb_rename_folder.Checked == true)
            {
                flag_auto_rename_dir_mode = true;  // 自動修正資料夾名模式
                flag_auto_rename_file_mode = false;  // 自動修正檔名模式
            }
            else
            {
                flag_auto_rename_dir_mode = false;  // 自動修正資料夾名模式
                flag_auto_rename_file_mode = true;  // 自動修正檔名模式
            }

            show_item_location_listview();

            search_foldername = tb_foldername1.Text;
            tb_foldername1_text_old = search_foldername;

            do_my_export(search_foldername, bt_export_video);

            cb_auto_rename.Checked = false;
        }

        private void tabControl1_SelectedIndexChanged(object sender, EventArgs e)
        {
            int x_st = 8;
            int y_st = 10;
            int dx = 45 + 5;
            int dy = 45 + 5;
            int yy = 20;
            pictureBox1.Visible = false;
            groupBox_folder.Visible = true;
            groupBox_search.Visible = true;

            tab_control_index = tabControl1.SelectedIndex;
            if (tabControl1.SelectedTab == tabPage0)
            {
                //richTextBox1.Text += "進入 資料夾 頁\n";
                //相當於移動2個控件
                tabControl1.SelectedTab.Controls.Add(bt_delete_file);
                tabControl1.SelectedTab.Controls.Add(bt_open_folder);

                bt_delete_file.Location = new Point(x_st + dx * 7, y_st + dy * 0);
                bt_open_folder.Location = new Point(x_st + dx * 8, y_st + dy * 0);
                pictureBox1.Visible = false;
            }
            else if (tabControl1.SelectedTab == tabPage1)
            {
                //richTextBox1.Text += "進入 檔案 頁\n";

                //相當於移動6個控件
                tabControl1.SelectedTab.Controls.Add(cb_limit_min);
                tabControl1.SelectedTab.Controls.Add(tb_limit_min);
                tabControl1.SelectedTab.Controls.Add(cb_limit_max);
                tabControl1.SelectedTab.Controls.Add(tb_limit_max);
                tabControl1.SelectedTab.Controls.Add(bt_delete_file);
                tabControl1.SelectedTab.Controls.Add(bt_open_folder);

                //第1頁 檔案 搜尋條件
                //搜尋大檔, 下限
                cb_limit_min.Location = new Point(x_st + dx * 1, y_st + yy * 0);
                tb_limit_min.Size = new Size(50, 100);
                tb_limit_min.Location = new Point(x_st + dx * 1 + 115, y_st + dy * 0 - 10 + 2);
                //搜尋小檔, 上限
                cb_limit_max.Location = new Point(x_st + dx * 1, y_st + yy * 1);
                tb_limit_max.Size = new Size(50, 100);
                tb_limit_max.Location = new Point(x_st + dx * 1 + 115, y_st + dy * 0 + 18 + 2);

                bt_delete_file.Location = new Point(x_st + dx * 7, y_st + dy * 0);
                bt_open_folder.Location = new Point(x_st + dx * 8, y_st + dy * 0);
                pictureBox1.Visible = false;
            }
            else if (tabControl1.SelectedTab == tabPage2)
            {
                //richTextBox1.Text += "進入 影片 頁\n";

                //相當於移動6個控件
                tabControl1.SelectedTab.Controls.Add(cb_limit_min);
                tabControl1.SelectedTab.Controls.Add(tb_limit_min);
                tabControl1.SelectedTab.Controls.Add(cb_limit_max);
                tabControl1.SelectedTab.Controls.Add(tb_limit_max);
                tabControl1.SelectedTab.Controls.Add(bt_delete_file);
                tabControl1.SelectedTab.Controls.Add(bt_open_folder);

                //第1頁 檔案 搜尋條件
                //搜尋大檔, 下限
                cb_limit_min.Location = new Point(x_st + dx * 3, y_st + yy * 0);
                tb_limit_min.Size = new Size(50, 100);
                tb_limit_min.Location = new Point(x_st + dx * 3 + 115, y_st + dy * 0 - 10 + 2);
                //搜尋小檔, 上限
                cb_limit_max.Location = new Point(x_st + dx * 3, y_st + yy * 1);
                tb_limit_max.Size = new Size(50, 100);
                tb_limit_max.Location = new Point(x_st + dx * 3 + 115, y_st + dy * 0 + 18 + 2);

                bt_delete_file.Location = new Point(x_st + dx * 7, y_st + dy * 0);
                bt_open_folder.Location = new Point(x_st + dx * 8, y_st + dy * 0);
                pictureBox1.Visible = false;
            }
            else if (tabControl1.SelectedTab == tabPage3)
            {
                //richTextBox1.Text += "進入 搜尋 頁\n";
                //相當於移動2個控件
                tabControl1.SelectedTab.Controls.Add(bt_delete_file);
                tabControl1.SelectedTab.Controls.Add(bt_open_folder);

                bt_delete_file.Location = new Point(x_st + dx * 7, y_st + dy * 0);
                bt_open_folder.Location = new Point(x_st + dx * 8, y_st + dy * 0);

                groupBox_folder.Visible = false;
                groupBox_search.Visible = false;
                pictureBox1.Visible = false;
            }
            else if (tabControl1.SelectedTab == tabPage4)
            {
                //richTextBox1.Text += "進入 磁碟 頁\n";
                groupBox_folder.Visible = false;
                groupBox_search.Visible = false;
                pictureBox1.Visible = true;
            }
            else if (tabControl1.SelectedTab == tabPage5)
            {
                richTextBox1.Text += "進入 檔名檢查 頁\n";
                groupBox_folder.Visible = false;
                groupBox_search.Visible = false;
                pictureBox1.Visible = false;
                listView_dir.Visible = false;
                listView_file.Visible = false;
                listView_video.Visible = false;
                listView_rename_dir.Visible = false;
                listView_rename_file.Visible = false;
                bt_clear2.Visible = false;

                x_st = 10;
                y_st = 10;
                dx = 200 + 10;
                dy = 60 + 10;
                x_st += 40;

                int W = (1240 + 180 + 8 - 160) / 2;
                int dd = 110;
                richTextBox1.Size = new Size(W, 700);
                richTextBox1.Location = new Point(x_st + dx * 2 + dd, y_st + dy * 1 + 24 + 50);
                richTextBox2.Size = new Size(W, 700);
                richTextBox2.Location = new Point(x_st + dx * 2 + dd + W, y_st + dy * 1 + 24 + 50);
                richTextBox2.Visible = true;

                this.richTextBox1.Text = "\n二南堂法帖.part01.rar\n二南堂法帖.part02.rar\n二南堂法帖.part03.rar\n二南堂法帖.part04.rar\n中國龍中文字庫50套專業版.rar\n文鼎注音小博士67套字集.rar\n金梅字型~字之藏.rar\n華康手書風I~妙筆生花.rar\n華康手書風II~字得奇樂.rar\n華康金蝶2010.part01.rar\n華康金蝶2010.part02.rar\n華康金蝶2010.part03.rar\n華康金蝶2010.part04.rar\n";
                //this.richTextBox2.Text = "\n金梅字型~字之藏.rar\n華康手書風I~妙筆生花.rar\n華康手書風II~字得奇樂.rar\n華康金蝶2010.part01.rar\n";
                this.richTextBox2.Text = "\n金梅字型~字之藏.rar\n華康手書風I~妙筆生花.rar\n華康\n華康金蝶2010.part01.rar\n";
            }
            else if (tabControl1.SelectedTab == tabPage6)
            {
                //richTextBox1.Text += "進入 其他 頁\n";
                pictureBox1.Visible = false;
                groupBox_folder.Visible = false;
                groupBox_search.Visible = false;
                pictureBox1.Visible = false;
            }
            else
            {
                richTextBox1.Text += "進入 XXXX 頁\n";
            }
        }

        //------------------------------------------------------------  # 60個
        //------------------------------------------------------------  # 60個

        private void HDD_Scan()
        {
            comboBox_drive.Items.Clear();

            //使用 DriveInfo 類別來顯示目前系統上所有磁片磁碟機的相關資訊
            DriveInfo[] drives = DriveInfo.GetDrives();  // 找磁碟分割區
            foreach (DriveInfo drive in drives)
            {
                if (drive.IsReady == true)  // 使用IsReady屬性判斷裝置是否就緒
                {
                    comboBox_drive.Items.Add(drive.Name);
                }
            }

            /*   same
            if (comboBox_drive.Items.Count > 0)
                comboBox_drive.Text = comboBox_drive.Items[0].ToString();
            */
            if (drives.Length > 0)
            {
                comboBox_drive.Text = drives[0].ToString();
            }

            //if (comboBox_drive.Items.Count > 0)
            //comboBox_drive.Text = comboBox_drive.Items[0].ToString();

            if (drives.Length > 0)
            {
                comboBox_drive.Text = drives[0].ToString();
            }

            //same
            if (comboBox_drive.Items.Count > 0)
            {
                comboBox_drive.Text = comboBox_drive.Items[0].ToString();
            }
        }

        //------------------------------------------------------------  # 60個
        //------------------------------------------------------------  # 60個

        private void bt_disk00_Click(object sender, EventArgs e)
        {
            //讀取磁碟剩餘空間
            ulong freesize;
            freesize = GetFreeSpace("C");
            richTextBox1.Text += "磁碟C剩餘空間: " + freesize.ToString() + " bytes\n";
            /*
            freesize = GetFreeSpace("D");
            richTextBox1.Text += "磁碟D剩餘空間: " + freesize.ToString() + " bytes\n";

            freesize = GetFreeSpace("G");
            richTextBox1.Text += "磁碟G剩餘空間: " + freesize.ToString() + " bytes\n";
            */
        }

        /// <summary>
        /// 取得磁碟剩餘空間
        /// </summary>
        /// <param name="driveDirectoryName">驅動器名</param>
        /// <returns>剩餘空間</returns>
        private static ulong GetFreeSpace(string driveDirectoryName)
        {
            ulong freeBytesAvailable, totalNumberOfBytes, totalNumberOfFreeBytes;
            if (!driveDirectoryName.EndsWith(":\\"))
            {
                driveDirectoryName += ":\\";
            }
            GetDiskFreeSpaceEx(driveDirectoryName, out freeBytesAvailable, out totalNumberOfBytes, out totalNumberOfFreeBytes);
            return freeBytesAvailable;
        }

        [DllImport("kernel32.dll", EntryPoint = "GetDiskFreeSpaceEx")]
        public static extern int GetDiskFreeSpaceEx(string lpDirectoryName, out long lpFreeBytesAvailable, out long lpTotalNumberOfBytes, out long lpTotalNumberOfFreeBytes);
        private void button1_Click(object sender, EventArgs e)
        {
            //取得本機或網路磁碟機的磁碟訊息, 選擇磁碟或目錄
            FolderBrowserDialog fbd = new FolderBrowserDialog();
            if (fbd.ShowDialog() == DialogResult.OK)
            {
                long fb, ftb, tfb;
                string str = fbd.SelectedPath;
                richTextBox1.Text += "path : " + str + "\n";
                if (GetDiskFreeSpaceEx(str, out fb, out ftb, out tfb) != 0)
                {
                    string strfb = Convert.ToString(fb / 1024 / 1024 / 1024) + " G";
                    string strftb = Convert.ToString(ftb / 1024 / 1024 / 1024) + " G";
                    string strtfb = Convert.ToString(tfb / 1024 / 1024 / 1024) + " G";
                    richTextBox1.Text += "總空間" + strfb + "\n";
                    richTextBox1.Text += "可用空間" + strftb + "\n";
                    richTextBox1.Text += "總剩餘空間" + strtfb + "\n";
                }
                else
                {
                    richTextBox1.Text += "取得資料錯誤\n";
                }
            }
        }

        //------------------------------------------------------------  # 60個

        //取得硬碟資訊 ST
        // TBD [DllImport("kernel32.dll", EntryPoint = "GetDiskFreeSpaceEx")]
        // TBD public static extern int GetDiskFreeSpaceEx(string lpDirectoryName, out long lpFreeBytesAvailable, out long lpTotalNumberOfBytes, out long lpTotalNumberOfFreeBytes);

        private void bt_disk01_Click(object sender, EventArgs e)
        {
            //取得硬碟資訊

            string foldername = @"D:\_git\vcs\_1.data\______test_files1\__RW\_excel";
            long fb;
            long ftb;
            long tfb;
            if (GetDiskFreeSpaceEx(foldername, out fb, out ftb, out tfb) != 0)
            {
                richTextBox1.Text += "磁碟總容量：" + ByteConversionTBGBMBKB(Convert.ToInt64(ftb)) + "\n";
                richTextBox1.Text += "可用磁碟空間：" + ByteConversionTBGBMBKB(Convert.ToInt64(fb)) + "\n";
                richTextBox1.Text += "磁碟剩餘空間：" + ByteConversionTBGBMBKB(Convert.ToInt64(tfb)) + "\n";
            }
            else
            {
                richTextBox1.Text += "取得資料錯誤\n";
            }
        }

        //取得硬碟資訊 SP

        //------------------------------------------------------------  # 60個

        private void bt_disk02_Click(object sender, EventArgs e)
        {
            //GetLogicalDrives 1
            //GetLogicalDrives 1
            // 取得目前本機所有的磁碟機, GetLogicalDrives

            richTextBox1.Text += "列出Logical Drives\n";
            string[] drives = Environment.GetLogicalDrives();
            foreach (string drive in drives)
            {
                richTextBox1.Text += "\t" + drive + "\n";
            }

            //string[]
            drives = Environment.GetLogicalDrives();
            richTextBox1.Text += "系統磁碟機：" + string.Join(", ", drives) + "\n";

            richTextBox1.Text += string.Format("系統磁碟機：{0}", string.Join(", ", drives)) + "\n";


            //GetLogicalDrives 3
            //string[]
            drives = Environment.GetLogicalDrives();
            for (int i = 0; i < drives.Length; i++)
            {
                richTextBox1.Text += "磁碟名稱 :" + drives[i] + "\n";
                richTextBox1.Text += "全部大小 :" + GetHardDiskTotalSize(i).ToString() + " G" + "\n";
                richTextBox1.Text += "可用大小 :" + GetHardDiskFreeSize(i).ToString() + " G" + "\n";
            }

            richTextBox1.Text += "取得所有邏輯分區\n";

            //string[]
            drives = Directory.GetLogicalDrives();  // 取得所有邏輯磁碟機
            foreach (string drive in drives)
            {
                richTextBox1.Text += "drive : " + drive + "\n";
            }
        }

        /// <summary>
        /// 獲取磁盤總空間
        /// </summary>
        /// <param name="i">獲取磁盤需要的下標 0 C盤, 1 D盤</param>
        /// <returns>磁盤總空間 long類型</returns>
        public static long GetHardDiskTotalSize(int i)
        {
            long totalSize = new long();
            DriveInfo[] drives = DriveInfo.GetDrives();  // 找磁碟分割區
            if (drives[i].IsReady == true)
            {
                totalSize = drives[i].TotalSize / (1024L * 1024 * 1024);
                return totalSize;
            }
            else
            {
                return 0;
            }
        }

        public static long GetHardDiskFreeSize(int i)
        {
            long freeSize = new long();
            DriveInfo[] drives = DriveInfo.GetDrives();  // 找磁碟分割區
            if (drives[i].IsReady == true)
            {
                freeSize = drives[i].AvailableFreeSpace / (1024 * 1024 * 1024);
                return freeSize;
            }
            else
            {
                return 0;
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_disk03_Click(object sender, EventArgs e)
        {
            //取得磁碟資訊
            //使用DriveInfo來遍歷磁片及其分區資訊
            //對磁碟空間資訊進行遍歷了，此外DriveInfo只有在普通WINFORM中可以調用，WINCE專案中未封裝此類。
            //獲取磁片設備
            //DriveInfo測試, 偵測磁碟裝置型態
            //獲取計算機磁盤空間
            //DriveInfo類的GetDrives()方法可以用來獲得計算機上的所有邏輯驅動器的名稱。
            //DriveInfo類的TotalSize屬性可義獲得磁盤的空間大小。

            DriveInfo[] drives = DriveInfo.GetDrives();  // 找磁碟分割區
            richTextBox1.Text += "系統共有 " + drives.Length.ToString() + " 部磁碟機" + "\n";
            foreach (DriveInfo drive in drives)
            {
                richTextBox1.Text += drive.Name + "\t";
            }
            richTextBox1.Text += "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //取得單一磁碟資訊：
            //DriveInfo drive = new DriveInfo(@"C:\");

            foreach (DriveInfo drive in drives)
            {
                richTextBox1.Text += "磁碟分割號 : " + drive.Name + "\n";
                richTextBox1.Text += "磁碟類型DriveType : " + drive.DriveType + "\n";

                richTextBox1.Text += "抓到磁碟分割區 : " + drive.ToString() + "\n";
                richTextBox1.Text += "磁碟分割號 : " + drive.Name + "\n";
                richTextBox1.Text += "Drive : " + drive.Name + "\tFile type : " + drive.DriveType + "\n";

                if (drive.IsReady == true)  // 使用IsReady屬性判斷裝置是否就緒
                {
                    richTextBox1.Text += "磁碟 : " + drive.ToString() + " 已就緒" + "\n";

                    richTextBox1.Text += "RootDirectory : " + drive.RootDirectory + "\n";
                    richTextBox1.Text += "磁碟標籤 : " + drive.VolumeLabel + "\n";
                    richTextBox1.Text += "磁碟格式 : " + drive.DriveFormat + "\n";
                    richTextBox1.Text += "已使用空間 : " + (drive.TotalSize - drive.AvailableFreeSpace).ToString() + " 個位元組\t" + ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize - drive.AvailableFreeSpace)) + "\n";
                    richTextBox1.Text += "可用空間 : " + drive.AvailableFreeSpace.ToString() + " 個位元組\t"
                        + ByteConversionTBGBMBKB(Convert.ToInt64(drive.AvailableFreeSpace)) + "\t( "
                        + ((float)drive.AvailableFreeSpace / (float)drive.TotalSize).ToString("P", CultureInfo.InvariantCulture) + " )\n";
                    richTextBox1.Text += "磁碟容量 : " + drive.TotalSize.ToString() + " 個位元組\t" + ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize)) + "\n";
                    richTextBox1.Text += "磁碟容量 : " + drive.TotalSize.ToString() + " 個位元組\n";
                    richTextBox1.Text += "可用空間總量 : " + drive.TotalFreeSpace.ToString() + " 個位元組\n";
                }
                else
                {
                    richTextBox1.Text += "磁碟 : " + drive.ToString() + " 未就緒" + "\n";
                }
                richTextBox1.Text += "------------------------------\n";  // 30個
            }

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //取得磁碟資訊
            //C#獲取硬盤序列號
            string sVol = GetVolOf("C");
            richTextBox1.Text += "xxx : " + sVol + "\n";

            //------------------------------------------------------------  # 60個

            //取得磁碟資訊
            string drive_letter = "C:";

            uint serial_number = 0;
            uint max_component_length = 0;
            StringBuilder sb_volume_name = new StringBuilder(256);
            UInt32 file_system_flags = new UInt32();
            StringBuilder sb_file_system_name = new StringBuilder(256);

            if (GetVolumeInformation1(drive_letter, sb_volume_name, (UInt32)sb_volume_name.Capacity, ref serial_number, ref max_component_length, ref file_system_flags, sb_file_system_name, (UInt32)sb_file_system_name.Capacity) == 0)
            {
                richTextBox1.Text += "無法取得磁碟資訊\n";
            }
            else
            {
                richTextBox1.Text += "磁碟名稱 : " + drive_letter + "\n";
                richTextBox1.Text += "磁碟名稱 : " + sb_volume_name.ToString() + "\n";
                richTextBox1.Text += "序號 : " + serial_number.ToString() + "\n";
                richTextBox1.Text += "Max Component Length\t" + max_component_length.ToString() + "\n";
                richTextBox1.Text += "檔案系統 : " + sb_file_system_name.ToString() + "\n";
                richTextBox1.Text += "Flags\t" + "&&H" + file_system_flags.ToString("x") + "\n";
            }
        }

        [DllImport("kernel32.dll")]
        private static extern long GetVolumeInformation1(
            string PathName,
            StringBuilder VolumeNameBuffer,
            UInt32 VolumeNameSize,
            ref UInt32 VolumeSerialNumber,
            ref UInt32 MaximumComponentLength,
            ref UInt32 FileSystemFlags,
            StringBuilder FileSystemNameBuffer,
            UInt32 FileSystemNameSize
        );


        [DllImport("kernel32.dll")]
        private static extern int GetVolumeInformation1(
            string lpRootPathName,
            string lpVolumeNameBuffer,
            int nVolumeNameSize,
            ref int lpVolumeSerialNumber,
            int lpMaximumComponentLength,
            int lpFileSystemFlags,
            string lpFileSystemNameBuffer,
            int nFileSystemNameSize
            );

        public static string GetVolOf(string drvID)
        {
            const int MAX_FILENAME_LEN = 256;
            int retVal = 0;
            int a = 0;
            int b = 0;
            string str1 = null;
            string str2 = null;

            int i = GetVolumeInformation1(
            drvID + @":\",
            str1,
            MAX_FILENAME_LEN,
            ref retVal,
            a,
            b,
            str2,
            MAX_FILENAME_LEN
            );

            return retVal.ToString("x");
        }

        //------------------------------------------------------------  # 60個

        private void bt_disk04_Click(object sender, EventArgs e)
        {
            //找資料夾所在的硬碟的標籤
            //找資料夾所在的硬碟的標籤

            string path = String.Empty;

            path = @"D:\_git\vcs\_1.data\______test_files1\_case1";

            richTextBox1.Text += "\n資料夾路徑" + path + "\n";

            if (File.Exists(path))
            {
                richTextBox1.Text += "是個檔案\n";
            }
            else if (Directory.Exists(path))
            {
                //richTextBox1.Text += "是個資料夾\n";

                DirectoryInfo di = new DirectoryInfo(path);//輸入檔案夾
                /*
                richTextBox1.Text += "Name : " + di.Name + "\n";
                richTextBox1.Text += "FullName : " + di.FullName + "\n";
                richTextBox1.Text += "Parent : " + di.Parent + "\n";
                richTextBox1.Text += "Root : " + di.Root + "\n";
                */

                DriveInfo drive = new DriveInfo(di.Root.ToString());

                if (drive.IsReady == true)  // 使用IsReady屬性判斷裝置是否就緒
                {
                    richTextBox1.Text += "\nAP." + drive.VolumeLabel + DateTime.Now.ToString(".yyyy.MMdd.HHmm") + "\n\n";

                    richTextBox1.Text += string.Format("{0,-10}{1,-15}", "磁碟 :", drive.ToString()) + "\n";
                    richTextBox1.Text += string.Format("{0,-10}{1,-15}", "標籤 :", drive.VolumeLabel) + "\n";
                    //richTextBox1.Text += string.Format("{0,-12}{1,-25}", "名稱 :", drive.Name) + "\n";
                    richTextBox1.Text += string.Format("{0,-12}{1,17}{2,-7}{3,10}",
                        "使用空間 :", (drive.TotalSize - drive.AvailableFreeSpace).ToString("N0", CultureInfo.InvariantCulture), " 個位元組", ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize - drive.AvailableFreeSpace))) + "\n";
                    double percentage = (double)drive.AvailableFreeSpace / (double)drive.TotalSize;
                    richTextBox1.Text += string.Format("{0,-12}{1,17}{2,-7}{3,10}{4,-10}",
                        "可用空間 :", drive.AvailableFreeSpace.ToString("N0", CultureInfo.InvariantCulture), " 個位元組",
                        ByteConversionTBGBMBKB(Convert.ToInt64(drive.AvailableFreeSpace)),
                        " ( " + percentage.ToString("P", CultureInfo.InvariantCulture) + " )")
                        + "\n";
                    richTextBox1.Text += string.Format("{0,-12}{1,17}{2,-7}{3,10}",
                        "磁碟容量 :", drive.TotalSize.ToString("N0", CultureInfo.InvariantCulture), " 個位元組", ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize))) + "\n";

                    richTextBox1.Text += "磁碟 : " + drive.ToString() + "\n";
                    richTextBox1.Text += "標籤 : " + drive.VolumeLabel + "\n";
                    richTextBox1.Text += "磁碟分割號 : " + drive.Name + "\n";
                    richTextBox1.Text += "空間 : " + Convert.ToString(drive.TotalSize / 1024 / 1024 / 1024) + "GB\n";
                    richTextBox1.Text += "已使用空間 :\t" + (drive.TotalSize - drive.AvailableFreeSpace).ToString() + " 個位元組\t" + ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize - drive.AvailableFreeSpace)) + "\n";
                    richTextBox1.Text += "可用空間 :\t\t" + drive.AvailableFreeSpace.ToString() + " 個位元組\t"
                        + ByteConversionTBGBMBKB(Convert.ToInt64(drive.AvailableFreeSpace)) + "\t( "
                        + ((float)drive.AvailableFreeSpace / (float)drive.TotalSize).ToString("P", CultureInfo.InvariantCulture) + " )\n";
                    richTextBox1.Text += "磁碟容量 :\t\t" + drive.TotalSize.ToString() + " 個位元組\t" + ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize)) + "\n";
                    /*
                    richTextBox1.Text += "格式 : " + drive.DriveFormat + "\n";
                    richTextBox1.Text += "型態 : " + drive.DriveType + "\n";
                    richTextBox1.Text += "根目錄 : " + drive.RootDirectory + "\n";
                    */
                }
                else
                {
                    richTextBox1.Text += "磁碟 " + drive.ToString() + "未就緒\n";
                }
            }
            else
            {
                richTextBox1.Text += "非合法路徑或檔案 : " + path + "\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_disk05_Click(object sender, EventArgs e)
        {
            //讀硬盤序列號
            //僅有類別, 還不會用

            IDE ide = new IDE();
        }

        //------------------------------------------------------------  # 60個

        private void bt_disk06_Click(object sender, EventArgs e)
        {
            //getDiskID TBD

            //getDiskID
            //通过GetVolumeInformation2获取
            var diskID = getDiskID();

            richTextBox1.Text += "取得 : " + diskID + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //获取进程所在盘符序列号

            CmdResult result;
            result = CmdExecute(new string[] { "vol" });
            richTextBox1.Text += "取得 : " + result.OutputData + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //获取C盘序列号
            result = CmdExecute(new string[] { "c:", "vol" });
            richTextBox1.Text += "取得 : " + result.OutputData + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個

            //获取D盘序列号
            result = CmdExecute(new string[] { "d:", "vol" });
            richTextBox1.Text += "取得 : " + result.OutputData + "\n";

            richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
        }

        /// <summary>
        /// GetVolumeInformation2
        /// </summary>
        /// <param name="lpRootPathName">欲获取信息的那个卷的根路径</param>
        /// <param name="lpVolumeNameBuffer">用于装载卷名（卷标）的一个字串 </param>
        /// <param name="nVolumeNameSize">lpVolumeNameBuffer字串的长度</param>
        /// <param name="lpVolumeSerialNumber">用于装载磁盘卷序列号的变量</param>
        /// <param name="lpMaximumComponentLength">指定一个变量，用于装载文件名每一部分的长度。例如，在“c:\component1\component2.ext”的情况下，它就代表component1或component2名称的长度 .</param>
        /// <param name="lpFileSystemFlags">用于装载一个或多个二进制位标志的变量。对这些标志位的解释如下：
        /// FS_CASE_IS_PRESERVED 文件名的大小写记录于文件系统
        /// FS_CASE_SENSITIVE 文件名要区分大小写
        /// FS_UNICODE_STORED_ON_DISK 文件名保存为Unicode格式
        /// FS_PERSISTANT_ACLS 文件系统支持文件的访问控制列表（ACL）安全机制
        /// FS_FILE_COMPRESSION 文件系统支持逐文件的进行文件压缩
        /// FS_VOL_IS_COMPRESSED 整个磁盘卷都是压缩的
        ///</param>
        /// <param name="lpFileSystemNameBuffer">指定一个缓冲区,用于装载文件系统的名称（如FAT，NTFS以及其他）       </param>
        /// <param name="nFileSystemNameSize">lpFileSystemNameBuffer字串的长度</param>
        /// <returns></returns>
        [DllImport("Kernel32.dll", CharSet = CharSet.Auto)]
        public static extern bool GetVolumeInformation2(string lpRootPathName, string lpVolumeNameBuffer, int nVolumeNameSize, ref int lpVolumeSerialNumber, int lpMaximumComponentLength, int lpFileSystemFlags, string lpFileSystemNameBuffer, int nFileSystemNameSize);
        /// <summary>
        /// 获取硬盘ID
        /// </summary>
        /// <returns></returns>
        public string getDiskID()
        {

            const int MAX_FILENAME_LEN = 256;
            int retVal = 0;
            int a = 0;
            int b = 0;
            string str1 = null;
            string str2 = null;


            GetVolumeInformation2(
                @"D:\",
                str1,
                MAX_FILENAME_LEN,
                ref retVal,
                a,
                b,
                str2,
                MAX_FILENAME_LEN);

            return Convert.ToString(retVal, 16).ToUpper();

        }
        /// <summary>
        /// 执行DOS命令
        /// </summary>
        /// <param name="commands">顺序执行命令列表</param>
        /// <param name="timeoutSecond">等待命令执行的时间（单位：秒），如果设定为0，则无限等待</param>
        /// <returns></returns>
        static CmdResult CmdExecute(string[] commands, int timeoutSecond = 0)
        {
            var output = new StringBuilder();
            var error = new StringBuilder();
            if (commands != null)
            {
                try
                {
                    using (var process = new Process())
                    {
                        var startInfo = new ProcessStartInfo();
                        startInfo.FileName = "cmd.exe";
                        //设定需要执行的命令
                        startInfo.UseShellExecute = false;
                        //不使用系统外壳程序启动
                        startInfo.RedirectStandardInput = true;
                        //重定向输入
                        startInfo.RedirectStandardOutput = true;
                        var filter = new Regex(@"^(Microsoft Windows|版权所有|(\(c\) \d{4} Microsoft Corporation)|([a-zA-Z]:(\\[^\\]*)+)\>)", RegexOptions.IgnoreCase | RegexOptions.ExplicitCapture);
                        process.OutputDataReceived += (object s, DataReceivedEventArgs e) =>
                        {
                            if (e.Data == null || filter.IsMatch(e.Data)) return;
                            output.Append(e.Data);
                        };
                        startInfo.RedirectStandardError = true;
                        process.ErrorDataReceived += (object s, DataReceivedEventArgs e) =>
                        {
                            if (e.Data == null) return;
                            error.Append(e.Data);
                        };
                        //重定向输出
                        startInfo.CreateNoWindow = true;
                        //不创建窗口
                        process.StartInfo = startInfo;
                        if (process.Start())
                        {
                            process.BeginOutputReadLine();
                            process.BeginErrorReadLine();
                            foreach (var command in commands)
                            {
                                process.StandardInput.WriteLine(command);
                            }
                            process.StandardInput.WriteLine("exit");
                            if (timeoutSecond == 0)
                            {
                                process.WaitForExit();
                            }
                            else
                            {
                                process.WaitForExit(timeoutSecond);
                            }
                        }
                    }
                }
                catch (Exception ex)
                {
                    error.Append(ex.ToString());
                }
            }
            return new CmdResult()
            {
                OutputData = output.ToString(),
                ErrorData = error.ToString()
            };
        }
        /// <summary>
        /// cmd执行结果
        /// </summary>
        class CmdResult
        {
            /// <summary>
            /// 程序正常输出
            /// </summary>
            public string OutputData { get; set; }
            /// <summary>
            /// 异常输出
            /// </summary>
            public string ErrorData { get; set; }
        }

        //------------------------------------------------------------  # 60個

        private void bt_disk07_Click(object sender, EventArgs e)
        {

        }

        private void bt_disk08_Click(object sender, EventArgs e)
        {
            // 批量修改*.cs檔的文字內容

            string oldString = "david";
            string newString = "peter";

            string currentFolder = Directory.GetCurrentDirectory();

            System.IO.SearchOption search_option = System.IO.SearchOption.AllDirectories;  // 多層
            //System.IO.SearchOption search_option = System.IO.SearchOption.TopDirectoryOnly;  // 單層

            //Directory.GetFiles()會先把所有符合的檔案全部找出來，再一次回傳。
            //Directory.EnumerateFiles()則是一邊找、一邊回傳。
            //GetFiles() => 一次全部拿回來像 List<string>
            //EnumerateFiles() => 逐筆產生像 yield return
            //foreach (string file in Directory.GetFiles(currentFolder, "*.cs", search_option))
            foreach (string file in Directory.EnumerateFiles(currentFolder, "*.cs", search_option))
            {
                //跳過一些檔案
                if (file.ToLower().Replace(" ", "").Contains("program.cs"))
                {
                    continue;
                }
                else if (file.ToLower().Replace(" ", "").Contains(".designer.cs"))
                {
                    continue;
                }
                else if (file.ToLower().Replace(" ", "").Contains("assemblyinfo.cs"))
                {
                    continue;
                }
                else if (file.ToLower().Replace(" ", "").Contains("csproj"))
                {
                    continue;
                }
                richTextBox1.Text += file + "\n";

                continue;

                //string text = File.ReadAllText(file);
                //text = text.Replace(oldString, newString);
                //File.WriteAllText(file, text);

                /*
                //指定UTF8編碼
                string text = File.ReadAllText(file, Encoding.UTF8);

                if (text.Contains(oldString))  // 需要才寫入檔案
                {
                    File.Copy(file, file + ".bak", true);  // 備份檔案
                    text = text.Replace(oldString, newString);
                    File.WriteAllText(file, text, Encoding.UTF8);
                }
                */

                /*
                //或者, 利用 Replace 的結果來判斷
                string newText = text.Replace(oldString, newString);
                if (text != newText)
                {
                    File.WriteAllText(file, newText);
                }
                */

                //直接利用 StreamReader 偵測編碼
                using (StreamReader sr = new StreamReader(file, true))
                {
                    string text = sr.ReadToEnd();

                    Encoding enc = sr.CurrentEncoding;

                    string newText = text.Replace(oldString, newString);

                    if (text != newText)
                    {
                        File.WriteAllText(file, newText, enc);
                    }
                }
            }
            richTextBox1.Text += "完成\n";
        }

        //------------------------------------------------------------  # 60個

        //版本一：只判斷 BOM
        public static Encoding DetectEncoding1(string fileName)
        {
            using (FileStream fs = new FileStream(fileName, FileMode.Open, FileAccess.Read))
            {
                byte[] bom = new byte[4];
                fs.Read(bom, 0, 4);

                // UTF-8 BOM
                if (bom[0] == 0xEF && bom[1] == 0xBB && bom[2] == 0xBF)
                {
                    return Encoding.UTF8;
                }

                // UTF-16 LE
                if (bom[0] == 0xFF && bom[1] == 0xFE)
                {
                    return Encoding.Unicode;
                }

                // UTF-16 BE
                if (bom[0] == 0xFE && bom[1] == 0xFF)
                {
                    return Encoding.BigEndianUnicode;
                }

                // UTF-32
                if (bom[0] == 0xFF && bom[1] == 0xFE && bom[2] == 0x00 && bom[3] == 0x00)
                {
                    return Encoding.UTF32;
                }
            }
            return Encoding.Default;
        }

        //版本二：額外判斷 UTF-8
        public static Encoding DetectEncoding2(string fileName)
        {
            byte[] data = File.ReadAllBytes(fileName);

            // 有 BOM
            // 看 BOM
            // EF BB BF 	UTF-8 BOM
            // FF FE 		UTF-16 LE
            // FE FF 		UTF-16 BE
            if (data.Length >= 3 && data[0] == 0xEF && data[1] == 0xBB && data[2] == 0xBF)
            {
                return new UTF8Encoding(true);
            }

            if (data.Length >= 2 && data[0] == 0xFF && data[1] == 0xFE)
            {
                return Encoding.Unicode;
            }

            if (data.Length >= 2 && data[0] == 0xFE && data[1] == 0xFF)
            {
                return Encoding.BigEndianUnicode;
            }

            // UTF8 無 BOM
            try
            {
                UTF8Encoding utf8 = new UTF8Encoding(false, true);
                utf8.GetString(data);
                return utf8;
            }
            catch
            {
            }

            // ANSI/Big5
            return Encoding.Default;
        }

        private void bt_disk09_Click(object sender, EventArgs e)
        {
            // 檢查一個檔案的編碼

            string[] filenames = new string[]
            {
                "D:/_git/vcs/_1.data/______test_files1/__text/Compressor.c",
                "D:/_git/vcs/_1.data/______test_files1/__text/Form1.cs.txt",
                "D:/_git/vcs/_1.data/______test_files1/__text/war_and_peace.txt",
                "D:/_git/vcs/_1.data/______test_files1/__text/王之渙_涼州詞.txt",
                "D:/_git/vcs/_1.data/______test_files1/__text/jap/饩Ⓚ丗钡冦冦葢轿瘅.txt",
                "D:/_git/vcs/_1.data/______test_files1/__text/sc/001川の流れのように.txt",
            };

            foreach (string filename in filenames)
            {
                richTextBox1.Text += filename + "\n";
                Encoding enc = DetectEncoding1(filename);
                richTextBox1.Text += enc + "\n";
                enc = DetectEncoding2(filename);
                richTextBox1.Text += enc + "\n";
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_disk10_Click(object sender, EventArgs e)
        {

        }

        private void bt_disk11_Click(object sender, EventArgs e)
        {

        }

        private void bt_disk12_Click(object sender, EventArgs e)
        {
            int row = person.Rank;//獲取行數
            int col1 = person.GetLength(1);//獲取指定維中的元 個數，這裡也就是列數了。（1表示的是第二維，0是第一維）
            int col2 = person.GetUpperBound(0) + 1;//獲取指定維度的上限，在 上一個1就是列數
            int num1 = person.Length;//獲取整個二維陣列的長度，即所有元 的個數

            richTextBox1.Text += "row = " + row.ToString() + "\n";
            richTextBox1.Text += "col1 = " + col1.ToString() + "\n";
            richTextBox1.Text += "col2 = " + col2.ToString() + "\n";
            richTextBox1.Text += "num1 = " + num1.ToString() + "\n";

            int total_persons = person.GetUpperBound(0) + 1;
            richTextBox1.Text += "total_persons = " + total_persons.ToString() + "\n";

            richTextBox1.Text += "檢查有無重複項\n";

            for (int i = 0; i < (total_persons - 1); i++)
            {
                for (int j = (i + 1); j < total_persons; j++)
                {
                    if (person[i, 1] == person[j, 1])
                    {
                        richTextBox1.Text += "相同項 i = " + i.ToString() + "\t" + person[i, 1] + "\n";
                        richTextBox1.Text += "相同項 j = " + j.ToString() + "\t" + person[j, 1] + "\n";
                    }
                }
            }
        }

        //------------------------------------------------------------  # 60個

        private void comboBox_drive_SelectedIndexChanged(object sender, EventArgs e)
        {
            richTextBox1.Text += "選中 : " + comboBox_drive.Text + "\n";

            //DriveInfo drive = new DriveInfo(comboBox_drive.Text); //same
            DriveInfo drive = new DriveInfo(comboBox_drive.SelectedItem.ToString());
            if (drive.IsReady == true)  // 使用IsReady屬性判斷裝置是否就緒
            {
                richTextBox1.Text += "  檔案系統名稱 : " + drive.DriveFormat + "\n";
                richTextBox1.Text += "  目前可用空間量: \t{0, 15} bytes" + drive.AvailableFreeSpace + "\n";
                richTextBox1.Text += "  可用空間總量: \t{0, 15} bytes" + drive.TotalFreeSpace + "\n";
                richTextBox1.Text += "  可儲存空間總量: \t{0, 15} bytes " + drive.TotalSize + "\n";

                richTextBox1.Text += "磁碟 : " + drive.ToString() + "\n";
                richTextBox1.Text += "名稱 : " + drive.Name + "\n";
                richTextBox1.Text += "標籤 : " + drive.VolumeLabel + "\n";
                richTextBox1.Text += "類型 : " + drive.DriveType + "\n";
                richTextBox1.Text += "格式 : " + drive.DriveFormat + "\n";
                richTextBox1.Text += "已使用空間 :\t" + (drive.TotalSize - drive.AvailableFreeSpace).ToString() + " 個位元組\t" + ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize - drive.AvailableFreeSpace)) + "\n";
                richTextBox1.Text += "可用空間 :\t\t" + drive.AvailableFreeSpace.ToString() + " 個位元組\t"
                    + ByteConversionTBGBMBKB(Convert.ToInt64(drive.AvailableFreeSpace)) + "\t( "
                    + ((float)drive.AvailableFreeSpace / (float)drive.TotalSize).ToString("P", CultureInfo.InvariantCulture) + " )\n";
                richTextBox1.Text += "磁碟容量 :\t\t" + drive.TotalSize.ToString() + " 個位元組\t" + ByteConversionTBGBMBKB(Convert.ToInt64(drive.TotalSize)) + "\n";
                richTextBox1.Text += "根目錄 : " + drive.RootDirectory + "\n";

                drawDiskSpace(drive.AvailableFreeSpace, drive.TotalSize);
            }
            else
            {
                richTextBox1.Text += "磁碟 " + drive.ToString() + "未就緒\n";
            }

            //another
            // Display information about the selected drive.
            string drive_letter = comboBox_drive.Text.Substring(0, 1);
            richTextBox1.Text += "drive_letter\t" + drive_letter + "\n";

            //DriveInfo
            drive = new DriveInfo(drive_letter);

            richTextBox1.Text += "IsReady\t" + drive.IsReady + "\n";
            richTextBox1.Text += "DriveType\t" + drive.DriveType + "\n";
            richTextBox1.Text += "Name\t" + drive.Name + "\n";
            richTextBox1.Text += "RootDirectory\t" + drive.RootDirectory.Name + "\n";

            if (drive.IsReady)
            {
                richTextBox1.Text += "DriveFormat\t" + drive.DriveFormat + "\n";
                richTextBox1.Text += "AvailableFreeSpace\t" + drive.AvailableFreeSpace.ToString() + "\n";
                richTextBox1.Text += "TotalFreeSize\t" + drive.TotalFreeSpace.ToString() + "\n";
                richTextBox1.Text += "TotalSize\t" + drive.TotalSize.ToString() + "\n";
                richTextBox1.Text += "VolumeLabel\t" + drive.VolumeLabel + "\n";
                richTextBox1.Text += "磁碟 : " + drive.ToString() + "\n";
                richTextBox1.Text += "標籤 : " + drive.VolumeLabel + "\n";
                richTextBox1.Text += "名稱 : " + drive.Name + "\n";
                richTextBox1.Text += "可用空間 : " + drive.AvailableFreeSpace + "\n";
                richTextBox1.Text += "可用大小 : " + drive.TotalSize + "\n";
                richTextBox1.Text += "可用總空間 : " + drive.TotalFreeSpace + "\n";
                richTextBox1.Text += "格式 : " + drive.DriveFormat + "\n";
                richTextBox1.Text += "型態 : " + drive.DriveType + "\n";
                richTextBox1.Text += "根目錄 : " + drive.RootDirectory + "\n";
            }
            else
            {
                richTextBox1.Text += "磁碟未Ready\n";
                richTextBox1.Text += "磁碟 " + drive.ToString() + "未就緒" + "\n";
            }
        }


        //private const int WIDTH = 100;
        void drawDiskSpace(long free, long total)
        {
            int WIDTH = 100;
            int x_st = 280;
            int y_st = 8;

            removeDrawDiskSpace();

            Graphics g = tabPage4.CreateGraphics();

            //g.DrawRectangle(Pens.Red, x_st, y_st, WIDTH, WIDTH);

            Brush b;
            long used = total - free;

            int used_angle = (int)(used * 360 / total);
            //richTextBox1.Text += "used_angle = " + used_angle.ToString() + "\n";

            b = new SolidBrush(Color.LightGreen);
            g.FillEllipse(b, x_st + WIDTH / 10, y_st + WIDTH / 10, WIDTH * 80 / 100, WIDTH * 80 / 100);

            b = new SolidBrush(Color.Red);
            g.FillPie(b, x_st + WIDTH / 10, y_st + WIDTH / 10, WIDTH * 80 / 100, WIDTH * 80 / 100, -180, used_angle);

            b = new SolidBrush(Color.White);
            g.FillEllipse(b, x_st + WIDTH / 4, y_st + WIDTH / 4, WIDTH / 2, WIDTH / 2);
        }

        //移除按鈕部分,  一趟並不會將所有panel上的button回傳, 所以加入while迴圈, 真是神奇驚訝 
        void removeDrawDiskSpace()
        {
            bool flag_do_remove = true;
            while (flag_do_remove == true)
            {
                bool flag_do_remove_this = false;
                foreach (Control con in this.Controls)
                {
                    //System.String strControlTag = con.Tag.ToString();//获得控件的標籤, 不能用此, 因為不一定有Tag可以ToString
                    if (con.Tag != null)
                    {
                        if (con.Tag.ToString() == "show_disk_space")
                        {
                            this.Controls.Remove(con);
                            flag_do_remove_this = true;
                        }
                    }
                }
                if (flag_do_remove_this == false)
                {
                    flag_do_remove = false;
                }
            }
        }

        private void bt_show_disk_info_Click(object sender, EventArgs e)
        {
            comboBox_drive_SelectedIndexChanged(sender, e);

            draw_drive_info(comboBox_drive.Text);
        }

        void draw_drive_info(string drive_name)
        {
            richTextBox1.Text += drive_name + "\n";
            Graphics g = this.pictureBox1.CreateGraphics();  // 创建Graphics绘图对象
            g.Clear(Color.White);

            DriveInfo drive = new DriveInfo(drive_name);  // 实例化DriveInfo
            if (drive.IsReady == true)  // 使用IsReady屬性判斷裝置是否就緒
            {
                float tsize = drive.TotalSize;  // 获得磁盘的总容量
                float fsize = drive.TotalFreeSpace;  // 获取剩余容量
                Pen pen1 = new Pen(Color.Red);  // 创建画笔对象
                Brush brush1 = new SolidBrush(Color.WhiteSmoke);  // 创建笔刷
                Brush brush2 = new SolidBrush(Color.LimeGreen);  // 创建笔刷
                Brush brush3 = new SolidBrush(Color.RoyalBlue);  // 创建笔刷
                Font font1 = new Font("Courier New", 14, FontStyle.Bold);  // 设置字体
                Font font2 = new Font("標楷體", 8);  // 设置字体
                g.DrawString("磁碟容量分析", font1, brush2, new Point(15, 10));  // 绘制文本
                float angle1 = Convert.ToSingle((360 * (Convert.ToSingle(fsize / 100000000000) / Convert.ToSingle(tsize / 100000000000))));  // 计算绿色饼形图的范围
                float angle2 = Convert.ToSingle((360 * (Convert.ToSingle((tsize - fsize) / 100000000000) / Convert.ToSingle(tsize / 100000000000))));  // 计算蓝色饼形图的范围
                // 调用Graphics对象的FillPie方法绘制饼形图
                g.FillPie(brush2, 15, 35, 150, 150, 0, angle1);
                g.FillPie(brush3, 15, 35, 150, 150, angle1, angle2);

                g.DrawRectangle(pen1, 10, 235 - 40, 200 - 30, 50);
                g.FillRectangle(brush2, 15, 205, 20, 10);
                g.DrawString("磁碟剩餘容量:" + drive.TotalFreeSpace / 1000 + "KB", font2, brush2, 40, 245 - 40);
                g.FillRectangle(brush3, 15, 225, 20, 10);
                g.DrawString("磁碟已用容量:" + (drive.TotalSize - drive.TotalFreeSpace) / 1000 + "KB", font2, brush3, 40, 265 - 40);
            }
            else
            {
                richTextBox1.Text += "硬碟 : " + drive_name + " 未Ready\n";
                g.DrawString("硬碟 : " + drive_name + " 未Ready", new Font("標楷體", 24), new SolidBrush(Color.Blue), new PointF(10, 60));
            }
        }

        //------------------------------------------------------------  # 60個

        private void bt_open_text_file_Click(object sender, EventArgs e)
        {
            //載入, 會覆蓋原本rtb內的資料
            string filename = @"D:\_git\vcs\_2.vcs\my_vcs_lesson_6\_DiskDirectoryFile\vcs_DiskDirectoryFile1\tmp_filename.txt";

            //讀取純文字檔到richTextBox裏
            try
            {
                richTextBox1.LoadFile(filename, RichTextBoxStreamType.PlainText);  //將指定的文字檔載入到richTextBox
            }
            catch (FileNotFoundException)
            {
                richTextBox1.Text = "找不到檔案\n";
            }
        }

        private void bt_compare_text_Click(object sender, EventArgs e)
        {
            // 比較 richTextBox1 和 richTextBox2

            lb_compare_text1.Text = "比較\n";
            lb_compare_text2.Text = "";
            Application.DoEvents();

            //開始計時
            Stopwatch stopwatch = new Stopwatch();
            stopwatch.Start();

            string[] lines1 = richTextBox1.Lines;
            string[] lines2 = richTextBox2.Lines;
            //Array.Sort(lines1);
            //Array.Sort(lines2);
            richTextBox1.Lines = lines1;
            richTextBox2.Lines = lines2;

            int len1 = richTextBox1.Lines.Length;
            int len2 = richTextBox2.Lines.Length;
            //richTextBox1.Text += "len1 = " + len1.ToString() + "\n";
            //richTextBox1.Text += "len2 = " + len2.ToString() + "\n";

            int match_count = 0;
            string match_result = string.Empty;

            for (int j = 0; j < len2; j++)
            {
                string str2 = lines2[j].ToLower();
                if (str2.Length == 0)
                {
                    continue;
                }

                string str2_sn = get_shortname(str2);  //取得 shortname

                for (int i = 0; i < len1; i++)
                {
                    string str1 = lines1[i].ToLower();
                    if (str1.Length == 0)
                    {
                        continue;
                    }

                    string str1_sn = get_shortname(str1);  //取得 shortname

                    //  其他的化簡

                    if (str1_sn.Contains(str2_sn) == true)
                    {
                        match_count++;
                        match_result += lines1[i] + "\n";
                        /*
                        string text = lines1[i];
                        richTextBox1.Select(richTextBox1.Text.IndexOf(text), text.Length);
                        richTextBox1.SelectionColor = Color.Red;
                        //richTextBox1.Text += "(" + richTextBox1.Text.IndexOf(text).ToString() + ", " + text.Length.ToString() + ")\n";
                        */
                    }
                }
            }

            if (match_count > 0)
            {
                richTextBox1.Text = match_result + "\n";
            }
            lb_compare_text1.Text = "符合 : " + match_count.ToString() + " 項\n";

            stopwatch.Stop();
            lb_compare_text2.Text = "時間: " + ((float)stopwatch.ElapsedMilliseconds / 1000).ToString("F2") + " 秒";
        }

        private void bt_compare_text_info_Click(object sender, EventArgs e)
        {
            int len1 = richTextBox1.Lines.Length;
            int len2 = richTextBox2.Lines.Length;
            lb_compare_text1.Text = "len1 = " + len1.ToString();
            lb_compare_text2.Text = "len2 = " + len2.ToString();
        }

        //------------------------------------------------------------  # 60個
    }
    //讀硬盤序列號
    public class IDE
    {
        [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Ansi)]
        internal struct IDSECTOR
        {
            public ushort wGenConfig;
            public ushort wNumCyls;
            public ushort wReserved;
            public ushort wNumHeads;
            public ushort wBytesPerTrack;
            public ushort wBytesPerSector;
            public ushort wSectorsPerTrack;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 3)]
            public ushort[] wVendorUnique;
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 20)]
            public string sSerialNumber;
            public ushort wBufferType;
            public ushort wBufferSize;
            public ushort wECCSize;
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 8)]
            public string sFirmwareRev;
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 40)]
            public string sModelNumber;
            public ushort wMoreVendorUnique;
            public ushort wDoubleWordIO;
            public ushort wCapabilitIEs;
            public ushort wReserved1;
            public ushort wPIOTiming;
            public ushort wDMATiming;
            public ushort wBS;
            public ushort wNumCurrentCyls;
            public ushort wNumCurrentHeads;
            public ushort wNumCurrentSectorsPerTrack;
            public uint ulCurrentSectorCapacity;
            public ushort wMultSectorStuff;
            public uint ulTotalAddressableSectors;
            public ushort wSingleWordDMA;
            public ushort wMultiWordDMA;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 128)]
            public byte[] bReserved;
        }

        [StructLayout(LayoutKind.Sequential)]
        internal struct DRIVERSTATUS
        {
            public byte bDriverError;
            public byte bIDEStatus;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 2)]
            public byte[] bReserved;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 2)]
            public uint[] dwReserved;
        }

        [StructLayout(LayoutKind.Sequential)]
        internal struct SENDCMDOUTPARAMS
        {
            public uint cBufferSize;
            public DRIVERSTATUS DriverStatus;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 513)]
            public byte[] bBuffer;
        }

        [StructLayout(LayoutKind.Sequential, CharSet = CharSet.Ansi)]
        internal struct SRB_IO_CONTROL
        {
            public uint HeaderLength;
            [MarshalAs(UnmanagedType.ByValTStr, SizeConst = 8)]
            public string Signature;
            public uint Timeout;
            public uint ControlCode;
            public uint ReturnCode;
            public uint Length;
        }

        [StructLayout(LayoutKind.Sequential)]
        internal struct IDEREGS
        {
            public byte bFeaturesReg;
            public byte bSectorCountReg;
            public byte bSectorNumberReg;
            public byte bCylLowReg;
            public byte bCylHighReg;
            public byte bDriveHeadReg;
            public byte bCommandReg;
            public byte bReserved;
        }

        [StructLayout(LayoutKind.Sequential)]
        internal struct SENDCMDINPARAMS
        {
            public uint cBufferSize;
            public IDEREGS irDriveRegs;
            public byte bDriveNumber;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 3)]
            public byte[] bReserved;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 4)]
            public uint[] dwReserved;
            public byte bBuffer;
        }

        [StructLayout(LayoutKind.Sequential)]
        internal struct GETVERSIONOUTPARAMS
        {
            public byte bVersion;
            public byte bRevision;
            public byte bReserved;
            public byte bIDEDeviceMap;
            public uint fCapabilitIEs;
            [MarshalAs(UnmanagedType.ByValArray, SizeConst = 4)]
            public uint[] dwReserved; // For future use.
        }

        [DllImport("kernel32.dll")]
        private static extern int CloseHandle(uint hObject);

        [DllImport("kernel32.dll")]
        private static extern int DeviceIoControl(uint hDevice,
        uint dwIoControlCode,
        ref SENDCMDINPARAMS lpInBuffer,
        int nInBufferSize,
        ref SENDCMDOUTPARAMS lpOutBuffer,
        int nOutBufferSize,
        ref uint lpbytesReturned,
        int lpOverlapped);

        [DllImport("kernel32.dll")]
        private static extern int DeviceIoControl(uint hDevice,
        uint dwIoControlCode,
        int lpInBuffer,
        int nInBufferSize,
        ref GETVERSIONOUTPARAMS lpOutBuffer,
        int nOutBufferSize,
        ref uint lpbytesReturned,
        int lpOverlapped);

        [DllImport("kernel32.dll")]
        private static extern uint CreateFile(string lpFileName,
        uint dwDesiredAccess,
        uint dwShareMode,
        int lpSecurityAttributes,
        uint dwCreationDisposition,
        uint dwFlagsAndAttributes,
        int hTemplateFile);

        private const uint GENERIC_READ = 0x80000000;
        private const uint GENERIC_WRITE = 0x40000000;
        private const uint FILE_SHARE_READ = 0x00000001;
        private const uint FILE_SHARE_WRITE = 0x00000002;
        private const uint OPEN_EXISTING = 3;
        private const uint INVALID_HANDLE_VALUE = 0xffffffff;
        private const uint DFP_GET_VERSION = 0x00074080;
        private const int IDE_ATAPI_IDENTIFY = 0xA1; // Returns ID sector for ATAPI.
        private const int IDE_ATA_IDENTIFY = 0xEC; // Returns ID sector for ATA.
        private const int IDENTIFY_BUFFER_SIZE = 512;
        private const uint DFP_RECEIVE_DRIVE_DATA = 0x0007c088;

        public static string Read(byte drive)
        {
            OperatingSystem os = Environment.OSVersion;
            if (os.Platform != PlatformID.Win32NT)
            {
                throw new NotSupportedException("僅支持WindowsNT/2000/XP");
            }
            //我沒有NT4，請哪位大大測試一下NT4下能不能用
            //if (os.Version.Major < 5) throw new NotSupportedException("僅支持WindowsNT/2000/XP");

            string driveName = "\\\\.\\PhysicalDrive" + drive.ToString();
            uint device = CreateFile(driveName, GENERIC_READ | GENERIC_WRITE, FILE_SHARE_READ | FILE_SHARE_WRITE, 0, OPEN_EXISTING, 0, 0);
            if (device == INVALID_HANDLE_VALUE)
            {
                return "";
            }

            GETVERSIONOUTPARAMS verPara = new GETVERSIONOUTPARAMS();
            uint bytRv = 0;
            if (0 != DeviceIoControl(device, DFP_GET_VERSION, 0, 0, ref verPara, Marshal.SizeOf(verPara), ref bytRv, 0))
            {
                if (verPara.bIDEDeviceMap > 0)
                {
                    byte bIDCmd = (byte)(((verPara.bIDEDeviceMap >> drive & 0x10) != 0) ? IDE_ATAPI_IDENTIFY : IDE_ATA_IDENTIFY);
                    SENDCMDINPARAMS scip = new SENDCMDINPARAMS();
                    SENDCMDOUTPARAMS scop = new SENDCMDOUTPARAMS();
                    scip.cBufferSize = IDENTIFY_BUFFER_SIZE;
                    scip.irDriveRegs.bFeaturesReg = 0;
                    scip.irDriveRegs.bSectorCountReg = 1;
                    scip.irDriveRegs.bCylLowReg = 0;
                    scip.irDriveRegs.bCylHighReg = 0;
                    scip.irDriveRegs.bDriveHeadReg = (byte)(0xA0 | ((drive & 1) << 4));
                    scip.irDriveRegs.bCommandReg = bIDCmd;
                    scip.bDriveNumber = drive;

                    if (0 != DeviceIoControl(device, DFP_RECEIVE_DRIVE_DATA, ref scip, Marshal.SizeOf(scip), ref scop, Marshal.SizeOf(scop), ref bytRv, 0))
                    {
                        StringBuilder s = new StringBuilder();
                        for (int i = 20; i < 40; i += 2)
                        {
                            s.Append((char)(scop.bBuffer[i + 1]));
                            s.Append((char)scop.bBuffer[i]);
                        }
                        CloseHandle(device);
                        return s.ToString().Trim();
                    }
                }
            }
            CloseHandle(device);
            return "";
        }
    }
}

//6060
//richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
//------------------------------------------------------------  # 60個
//3030
//richTextBox1.Text += "------------------------------\n";  // 30個
//------------------------------  # 30個

/*
            string save_filename = "filename_" + DateTime.Now.ToString("yyyyMMdd_HHmmss") + ".txt";

            FileStream filestream = System.IO.File.Open(save_filename, FileMode.Create);
            StreamWriter str_writer = new StreamWriter(filestream);

            // RTB 直接存檔
            //str_writer.WriteLine(richTextBox1.Text);

            // 只存檔案名稱資料
            for (i = 0; i < fileinfos.Count; i++)
            {
                string filename = fileinfos[i].filename;
                string mesg = string.Empty;
                //richTextBox1.Text += filename + "\n";

                FileInfo fi = new FileInfo(fileinfos[i].filepath + "\\" + filename);
                richTextBox1.Text += fi.FullName + "\t";
                richTextBox1.Text += ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\n";
                //mesg += fi.FullName + "\t";
                mesg += String.Format("{0,-50}", filename);
                //mesg += filename + "\t";
                //mesg += ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)) + "\t";
                mesg += String.Format("{0,-30}", ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)));
                richTextBox1.Text += "len = " + ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)).Length.ToString() + "\n";

                richTextBox1.Text += mesg + "\n";
                str_writer.WriteLine(mesg);
            }

            str_writer.Dispose();
            filestream.Close();

            richTextBox1.Text += "儲存資料完畢，檔案：" + save_filename + "\n";


//StreamReader sr = new StreamReader(saveFileDialog1.FileName);
//StreamReader sr = new StreamReader(fileName, Encoding.Default);	//Encoding.Default解決讀取一般編碼檔案中文字錯亂的問題

FileStream filestream = System.IO.File.Open(saveFileDialog1.FileName, FileMode.Create);
StreamWriter str_writer = new StreamWriter(filestream);

str_writer.WriteLine(richTextBox1.Text);
str_writer.Dispose();
filestream.Close();

richTextBox1.Text += "儲存資料完畢，檔案：" + saveFileDialog1.FileName + "\n";

//------------------------------------------------------------  # 60個

// 或許以後三種型態的資料結構要分開 dir / file / video
// TBD
folderinfos.Add(new MyFolderInfo(foldername, foldername, folder_size, datetime.now));
               
//------------------------------------------------------------  # 60個

// 全部內容
//richTextBox1.Text += "Name\tFolderName\tExt\tLength\tTime\n";
for (int i = 0; i < fileinfos.Count; i++)
{
    //richTextBox1.Text += string.Format("{0,-60}{1,-20}{2,20} X {3,20}{4,20}{5,20}",
    //fileinfos[i].filename, ByteConversionTBGBMBKB(Convert.ToInt64(fileinfos[i].filesize)), 
    //fileinfos[i].filepath, fileinfos[i].fileextension) + "\n";

    //richTextBox1.Text += fileinfos[i].filename + "\t" + fileinfos[i].filepath + "\t" + fileinfos[i].fileextension + "\t" + fileinfos[i].filesize + "\t" + "\n";

    //richTextBox1.Text += string.Format("{0,-60}{1,-20}{2,5} X {3,5}{4,5}{5,10}",
    //fi.FullName, ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)), w.ToString(), h.ToString(), f.Video[0].FrameRate.ToString(), f.General.DurationString) + "\n";

    //richTextBox1.Text += string.Format("{0,-60}{1,-60}{2,-60}{3,-60}{4,-60}", fileinfos[i].filename, fileinfos[i].filename, fileinfos[i].filename, fileinfos[i].filename, fileinfos[i].filename);
    //fi.FullName, ByteConversionTBGBMBKB(Convert.ToInt64(fi.Length)), w.ToString(), h.ToString(), f.Video[0].FrameRate.ToString(), f.General.DurationString) + "\n";
    richTextBox1.Text += string.Format("{0,-70}{1,-10}{2,-15}{3,-60}", fileinfos[i].filename, fileinfos[i].fileextension, ByteConversionTBGBMBKB(fileinfos[i].filesize), fileinfos[i].filepath) + "\n";
}

//------------------------------------------------------------  # 60個

兩個相同, 總共選擇的個數
int selectCount1 = listView1.SelectedIndices.Count;  // 總共選擇的個數
int selectCount2 = listView1.SelectedItems.Count;  // 總共選擇的個數

//------------------------------------------------------------  # 60個

StreamWriter sw = File.AppendText(filename1);
sw.Close();

string line;
StreamReader sr = File.OpenText(filename2);
while ((line = sr.ReadLine()) != null)
{
    richTextBox1.Text += line + "\n";
}
sr.Close();
*/
//------------------------------------------------------------  # 60個
/*
特大影片  >1080p
特小影片
特長影片  時間長
檔案容量特大 或者 容量最大的幾個檔案
*/
//------------------------------------------------------------  # 60個
/*
一般檔案匯出  檢查檔案大小限制  資料為 上層資料夾+檔名+容量
資料夾匯出 
影片檔案匯出  檢查檔案大小限制  資料為 上層資料夾+檔名+容量
Katfile匯出
*/
//------------------------------------------------------------  # 60個
/*
//看是一層還是多層
foreach (string filename in Directory.EnumerateFiles(foldername))
{
    long length = new FileInfo(filename).Length; // 這裡仍有物件建立成本
}

你的程式用 GetFiles / GetDirectories，會一次回傳整個陣列，造成記憶體壓力。

EnumerateFiles 是 lazy enumeration，邊取邊處理，效能更好。

csharp
foreach (string filename in Directory.EnumerateFiles(foldername))
{
    ProcessFile(filename);
}
foreach (string dir in Directory.EnumerateDirectories(foldername))
{
    ProcessDirectory(dir);
}

*/
//------------------------------------------------------------  # 60個

/*
_dir        資料夾模式
_file       檔案模式
_video      影片模式
*/
//------------------------------------------------------------  # 60個
/*
        void save_log_to_local_drive()
        {
            string filename = string.Empty;

            //磁碟資訊
            string hddname = string.Empty;
            int len = listBox1.Items.Count;
            richTextBox1.Text += "listbox 共有 " + len.ToString() + " 個項目\n";
            for (int i = 0; i < len; i++)
            {
                path = listBox1.Items[i].ToString();

                //找資料夾所在的硬碟的標籤

                //richTextBox1.Text += "\n資料夾路徑" + path + "\n";

                if (System.IO.File.Exists(path) == true)
                {
                    // path 是個 檔案
                    richTextBox1.Text += "是個檔案\n";
                }
                else if (Directory.Exists(path) == true)
                {
                    // path 是個 資料夾
                    DirectoryInfo d = new DirectoryInfo(path);//輸入檔案夾
                    richTextBox1.Text += "Name : " + d.Name + "\n";
                    richTextBox1.Text += "FullName : " + d.FullName + "\n";
                    richTextBox1.Text += "Parent : " + d.Parent + "\n";
                    richTextBox1.Text += "Root : " + d.Root + "\n";

                    DriveInfo drive = new DriveInfo(d.Root.ToString());

                    if (drive.IsReady == true)
                    {
                        hddname = drive.VolumeLabel;
                    }
                    else
                    {
                        richTextBox1.Text += "磁碟 " + drive.ToString() + "未就緒" + "\n";
                        hddname = "NotReady";
                    }
                }
                else
                {
                    richTextBox1.Text += "非合法路徑或檔案f\n";
                }
            }

            filename = "AP." + hddname + DateTime.Now.ToString(".yyyy.MMdd.HHmm") + ".txt";
            //不儲存磁碟資訊
            //filename = "AP." + DateTime.Now.ToString("yyyy.MMdd.HHmm") + ".txt";

            //建立一個檔案
            //StreamWriter sw = System.IO.File.CreateText(filename);
            FileStream fs = new FileStream(filename, FileMode.Create, FileAccess.Write);
            StreamWriter sw = new StreamWriter(fs, Encoding.GetEncoding("UTF-8"));   //指名編碼格式
            sw.Write(richTextBox1.Text);
            sw.Close();
            richTextBox1.Text += "存檔檔名: " + filename + "\n";
            richTextBox1.ScrollToCaret();       //RichTextBox顯示訊息自動捲動，顯示最後一行
        }

//------------------------------------------------------------  # 60個

*/

        //常字包含短字, 長字在前//若有包含字串的，多字的放前面即可
        //前長後短

/*
待刪除臨時檔名關鍵字
-4k
 FHD
-FHD
-HD

[.]                   Mywife-00668.HD.mp4   

WANZ-683.1080.mp4   
1pon-030224_001-1080p.mp4 xxxx保留 -1080p保留 .1080p刪除

IPX-879-C.mp4
IPZ-451-U.mp4
IPZ-568-UC.mp4

[.]                   AIAV-002_000^WM.mp4   
[.]                  AIAV-003-C_GG5.mp4   

//------------------------------------------------------------  # 60個

建議把：
string[] dirs = Directory.GetDirectories(foldername);
string[] filenames = Directory.GetFiles(foldername);

改成：

IEnumerable<string> dirs = Directory.EnumerateDirectories(foldername);
 
IEnumerable<string> files =Directory.EnumerateFiles(foldername);

因為 GetDirectories() 和 GetFiles() 會先把整個結果全部抓出來放進陣列，檔案很多時會等很久才能開始處理。

而 EnumerateDirectories()、EnumerateFiles() 是一邊找到一邊回傳：


public static void Rename(this FileInfo fi, string newName)
{
    fi.MoveTo(fi.Directory.FullName + "\\" + newName);
}
*/


