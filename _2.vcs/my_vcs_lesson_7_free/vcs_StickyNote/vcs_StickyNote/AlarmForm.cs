/*
這是設定鬧鐘的小視窗。
使用者可以選擇：
指定日期時間。
幾分鐘後提醒。
不需要另外使用 Designer。
*/
using System;
using System.Drawing;
using System.Windows.Forms;

namespace vcs_StickyNote
{
    public class AlarmForm : Form
    {
        private RadioButton rbDateTime;
        private RadioButton rbMinutes;

        private DateTimePicker datePicker;
        private NumericUpDown numMinutes;

        private Button btnOK;
        private Button btnCancel;

        public DateTime AlarmTime
        {
            get;
            private set;
        }

        public AlarmForm(DateTime? currentAlarm)
        {
            Text = "設定便條紙提醒";

            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            MinimizeBox = false;

            StartPosition = FormStartPosition.CenterParent;

            ClientSize = new Size(330, 180);

            rbDateTime = new RadioButton();
            rbDateTime.Text = "指定日期時間";
            rbDateTime.Location = new Point(20, 20);
            rbDateTime.AutoSize = true;

            datePicker = new DateTimePicker();
            datePicker.Format = DateTimePickerFormat.Custom;

            datePicker.CustomFormat = "yyyy/MM/dd HH:mm";

            datePicker.Location = new Point(40, 45);
            datePicker.Width = 240;

            rbMinutes = new RadioButton();
            rbMinutes.Text = "幾分鐘後提醒";
            rbMinutes.Location = new Point(20, 85);
            rbMinutes.AutoSize = true;

            numMinutes = new NumericUpDown();
            numMinutes.Minimum = 1;
            numMinutes.Maximum = 100000;
            numMinutes.Value = 120;
            numMinutes.Location = new Point(150, 83);
            numMinutes.Width = 100;

            btnOK = new Button();
            btnOK.Text = "確定";
            btnOK.Location = new Point(140, 135);

            btnCancel = new Button();
            btnCancel.Text = "取消";
            btnCancel.Location = new Point(230, 135);

            btnCancel.DialogResult = DialogResult.Cancel;

            Controls.Add(rbDateTime);
            Controls.Add(datePicker);
            Controls.Add(rbMinutes);
            Controls.Add(numMinutes);
            Controls.Add(btnOK);
            Controls.Add(btnCancel);

            if (currentAlarm.HasValue)
            {
                rbDateTime.Checked = true;
                datePicker.Value = currentAlarm.Value;
            }
            else
            {
                rbMinutes.Checked = true;
                datePicker.Value = DateTime.Now.AddHours(1);
            }

            btnOK.Click += BtnOK_Click;

            AcceptButton = btnOK;
            CancelButton = btnCancel;
        }

        private void BtnOK_Click(object sender, EventArgs e)
        {
            DateTime time;

            if (rbDateTime.Checked)
            {
                time = datePicker.Value;
            }
            else
            {
                time = DateTime.Now.AddMinutes((double)numMinutes.Value);
            }

            if (time <= DateTime.Now)
            {
                MessageBox.Show("提醒時間必須晚於現在時間。", "時間錯誤", MessageBoxButtons.OK, MessageBoxIcon.Warning);

                return;
            }

            AlarmTime = time;

            DialogResult = DialogResult.OK;

            Close();
        }
    }
}
