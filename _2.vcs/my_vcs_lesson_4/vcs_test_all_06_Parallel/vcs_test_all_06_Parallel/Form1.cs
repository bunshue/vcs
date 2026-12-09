using System;
using System.Collections.Generic;
using System.ComponentModel;
using System.Data;
using System.Drawing;
using System.Linq;
using System.Text;
using System.Windows.Forms;

using System.IO;
using System.Threading;
using System.Threading.Tasks;  // for Parallel
using System.Runtime.InteropServices;

namespace vcs_test_all_06_Parallel
{
    public partial class Form1 : Form
    {
        public Form1()
        {
            InitializeComponent();
        }

        private void Form1_Load(object sender, EventArgs e)
        {
            show_item_location();

            //------------------------------------------------------------  # 60個


        }

        void show_item_location()
        {
            //button
            int x_st = 10;
            int y_st = 10;
            int dx = 200 + 10;
            int dy = 60 + 10;
            button0.Location = new Point(x_st + dx * 0, y_st + dy * 0);
            button1.Location = new Point(x_st + dx * 0, y_st + dy * 1);
            button2.Location = new Point(x_st + dx * 0, y_st + dy * 2);
            button3.Location = new Point(x_st + dx * 0, y_st + dy * 3);
            button4.Location = new Point(x_st + dx * 0, y_st + dy * 4);
            button5.Location = new Point(x_st + dx * 0, y_st + dy * 5);

            richTextBox1.Size = new Size(500, 690);
            richTextBox1.Location = new Point(x_st + dx * 1, y_st + dy * 0);
            bt_clear.Location = new Point(richTextBox1.Location.X + richTextBox1.Size.Width - bt_clear.Size.Width, richTextBox1.Location.Y + richTextBox1.Size.Height - bt_clear.Size.Height);

            //針對某控件的邊緣 設定表單大小
            this.ClientSize = new Size(richTextBox1.Right + 10, richTextBox1.Bottom + 10);

            this.Text = "vcs_test_all_06_Parallel";

            //設定執行後的表單起始位置, 正中央
            this.StartPosition = FormStartPosition.Manual;
            this.Location = new Point((Screen.PrimaryScreen.Bounds.Width - this.Size.Width) / 2, (Screen.PrimaryScreen.Bounds.Height - this.Size.Height) / 2);
        }

        private void bt_clear_Click(object sender, EventArgs e)
        {
            richTextBox1.Clear();
        }

        //------------------------------------------------------------  # 60個

        private void button0_Click(object sender, EventArgs e)
        {
            richTextBox1.Text += "不使用平行計算\n";
            richTextBox1.Text += "假設有 10 個工作，每個工作要花 1 秒鐘\n";
            Application.DoEvents();

            DateTime start_time = DateTime.Now;

            for (int i = 0; i < 10; i++)
            {
                Thread.Sleep(1000);

                Console.WriteLine("Task " + i + " ThreadID=" + Thread.CurrentThread.ManagedThreadId);
            }

            Console.WriteLine("耗時 : " + (DateTime.Now - start_time).TotalSeconds.ToString("0.00") + " 秒");
            richTextBox1.Text += "耗時 : " + (DateTime.Now - start_time).TotalSeconds.ToString("0.00") + " 秒\n";
        }

        private void button1_Click(object sender, EventArgs e)
        {
            richTextBox1.Text += "使用平行計算\n";
            richTextBox1.Text += "假設有 10 個工作，每個工作要花 1 秒鐘\n";
            Application.DoEvents();

            DateTime start_time = DateTime.Now;

            Parallel.For(0, 10, i =>
            {
                Thread.Sleep(1000);

                Console.WriteLine("Task " + i + " ThreadID=" + Thread.CurrentThread.ManagedThreadId);
            });

            Console.WriteLine("耗時 : " + (DateTime.Now - start_time).TotalSeconds.ToString("0.00") + " 秒");
            richTextBox1.Text += "耗時 : " + (DateTime.Now - start_time).TotalSeconds.ToString("0.00") + " 秒\n";

            //------------------------------------------------------------  # 60個

            //限制最大平行數量
            ParallelOptions options = new ParallelOptions();
            string foldername = "D:/_git/vcs/_1.data/______test_files1";

            string[] files = Directory.GetFiles(foldername, "*.webp", SearchOption.AllDirectories);

            options.MaxDegreeOfParallelism = 4;

            //MaxDegreeOfParallelism = Environment.ProcessorCount;

            Parallel.ForEach(files, options, file =>
            {
                // do_something();
            });
        }

        private void button2_Click(object sender, EventArgs e)
        {
            //使用平行計算
            string foldername = "";

            string[] files = Directory.GetFiles(foldername, "*.webp", SearchOption.AllDirectories);

            DateTime start_time = DateTime.Now;

            Parallel.ForEach(files, file =>
            {
                string pngFile = Path.ChangeExtension(file, ".png");
                // do_something();
            });

            Console.WriteLine("耗時 : " + (DateTime.Now - start_time).TotalSeconds.ToString("0.00") + " 秒");
            richTextBox1.Text += "耗時 : " + (DateTime.Now - start_time).TotalSeconds.ToString("0.00") + " 秒\n";
        }

        //------------------------------------------------------------  # 60個

        void my_Work()
        {
            double x = 0;

            while (true)
            {
                x += Math.Sqrt(12345);
            }
        }

        private void button3_Click(object sender, EventArgs e)
        {
            /*
            double x = 0;

            while (true)
            {
                x += Math.Sqrt(12345);
            }
            */

            // 4個執行緒 => 4個core上執行
            Thread t1 = new Thread(my_Work);
            Thread t2 = new Thread(my_Work);
            Thread t3 = new Thread(my_Work);
            Thread t4 = new Thread(my_Work);

            t1.Start();
            t2.Start();
            t3.Start();
            t4.Start();
        }

        //------------------------------------------------------------  # 60個

        [DllImport("kernel32.dll")]
        static extern IntPtr GetCurrentThread();

        [DllImport("kernel32.dll")]
        static extern IntPtr SetThreadAffinityMask(IntPtr hThread, IntPtr dwThreadAffinityMask);

        static void Work(int threadNo, int cpuNo)
        {
            // CPU0=1 CPU1=2 CPU2=4 CPU3=8 ...

            IntPtr mask = (IntPtr)(1 << cpuNo);

            SetThreadAffinityMask(GetCurrentThread(), mask);

            Console.WriteLine("Thread " + threadNo + " Bound To CPU " + cpuNo);

            double x = 0;

            for (long i = 0; i < 1000000000; i++)
            {
                x += Math.Sqrt(i);
            }

            Console.WriteLine("Thread " + threadNo + " Finished");
        }

        private void button4_Click(object sender, EventArgs e)
        {
            //4個 Thread 分別綁定到不同 CPU
            //指定4個執行緒在4個core上執行

            Thread t1 = new Thread(() => Work(1, 0));
            Thread t2 = new Thread(() => Work(2, 1));
            Thread t3 = new Thread(() => Work(3, 2));
            Thread t4 = new Thread(() => Work(4, 3));

            t1.Start();
            t2.Start();
            t3.Start();
            t4.Start();

            t1.Join();
            t2.Join();
            t3.Join();
            t4.Join();

            Console.WriteLine("Done");
        }

        //------------------------------------------------------------  # 60個

        private void button5_Click(object sender, EventArgs e)
        {
            //Thread 資料

            int cc = Environment.ProcessorCount;
            richTextBox1.Text += "Environment.ProcessorCount : " + cc + "\n";

            richTextBox1.Text += "ThreadID : " + Thread.CurrentThread.ManagedThreadId + "\n";
        }
    }
}

//6060
//richTextBox1.Text += "------------------------------------------------------------\n";  // 60個
//------------------------------------------------------------  # 60個
//3030
//richTextBox1.Text += "------------------------------\n";  // 30個
//------------------------------  # 30個


