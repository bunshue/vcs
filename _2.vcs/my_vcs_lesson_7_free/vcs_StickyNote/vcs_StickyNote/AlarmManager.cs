// 這個類別負責讀取、儲存、修改及取消提醒。

using System;
using System.IO;
using System.Globalization;

namespace vcs_StickyNote
{
    public static class AlarmManager
    {
        public static string RootFolder
        {
            get
            {
                return Path.Combine(Environment.GetFolderPath(Environment.SpecialFolder.ApplicationData), "StickyNote");
            }
        }

        public static string GetAlarmFile(int id)
        {
            return Path.Combine(RootFolder, "Note" + id.ToString("D4"), "alarm.ini");
        }

        public static DateTime? GetAlarm(int id)
        {
            string file = GetAlarmFile(id);

            if (!File.Exists(file))
                return null;

            string[] lines = File.ReadAllLines(file);

            bool enabled = false;
            DateTime alarmTime = DateTime.MinValue;

            foreach (string line in lines)
            {
                string[] parts = line.Split(new char[] { '=' }, 2);

                if (parts.Length != 2)
                    continue;

                string key = parts[0].Trim();
                string value = parts[1].Trim();

                if (key == "Enabled")
                {
                    bool.TryParse(value, out enabled);
                }
                else if (key == "AlarmTime")
                {
                    DateTime.TryParseExact(
                        value,
                        "yyyy-MM-dd HH:mm:ss",
                        CultureInfo.InvariantCulture,
                        DateTimeStyles.None,
                        out alarmTime);
                }
            }

            if (!enabled || alarmTime == DateTime.MinValue)
                return null;

            return alarmTime;
        }

        public static void SetAlarm(int id, DateTime time)
        {
            string file = GetAlarmFile(id);

            Directory.CreateDirectory(Path.GetDirectoryName(file));

            string[] lines = new string[]
            {
                "Enabled=True",
                "AlarmTime=" + time.ToString("yyyy-MM-dd HH:mm:ss",CultureInfo.InvariantCulture)
            };

            File.WriteAllLines(file, lines);
        }

        public static void CancelAlarm(int id)
        {
            string file = GetAlarmFile(id);

            if (File.Exists(file))
                File.Delete(file);
        }
    }
}
