import math

#Use ecg = [0.1, 0.2, 1.2, 0.3, 0.1, 1.5, 0.2] for unit testing

class Numbers:
    def __init__(self, sum=0):
        self.sum = sum

    # 4.1 Factorial
    def factorial(self, number) -> int:
        if number < 0:
            raise ValueError("Negative not allowed")
        return math.factorial(number)
    
    #4.2 Add to sum
    def addToSum(self, number) -> None:
        '''Add to the sum'''
        self.sum += number

    #4.3 Subtract from sum
    def subtractFromSum(self, number) -> None:
        '''Remove from the sum'''
        self.sum -= number

    #4.4 Convert number to string
    def stringOfNumber(self, number) -> str:
        numbers = ["zero","one","two","three","four","five","six","seven","eight","nine"]
        if not isinstance(number, int):
            raise TypeError("Must be int")
        if 0 <= number <= 9:
            return numbers[number]
        raise ValueError("Out of range")


class ECG:
    def __init__(self):
        pass
    
     # 5.1 Detect peaks
    def detect_peaks(self, signal, threshold):
        '''
        Return list of peaks in an ECG signal
        
        A peak is such that it is a point above the threshold value,
        and is greater than the values to its left and right
        '''
        if len(signal) < 3:
            return []
        peaks = []
        # Check each point except edges
        for i in range(1, len(signal)-1):
            if signal[i] > threshold and signal[i] > signal[i-1] and signal[i] > signal[i+1]:
                peaks.append(i)
        return peaks

    # 5.2 Remove baseline (mean)
    def remove_baseline(self, signal):
        '''Remove the baseline from a provided signal'''
        if len(signal) == 0:
            raise ValueError("Signal cannot be empty")
        mean_val = sum(signal) / len(signal)
        return [x - mean_val for x in signal]
    
   # 5.3 Normalize signal
    def normalize(self, signal):
        '''Normalize a provided signal'''
        if len(signal) == 0:
            raise ValueError("Signal cannot be empty")
        max_val = max(abs(x) for x in signal)
        # Avoid division by zero
        if max_val == 0:
            return signal
        return [x / max_val for x in signal]

    #6.1 Counting peaks
    def count_peaks(self, signal, threshold):
        '''
        This function return the total number of peaks
        '''
        #peaks = 0 this should be chaged no need to initialize peak to zero first.
        peaks = self.detect_peaks(signal, threshold)

        # Return number of peaks
        return len(peaks)

    #6.2
    def rr_intervals(self, peaks, fs):
        '''
        Calculate the time between consecutive peaks (RR intervals)

        peaks is a list of detected peak positions
        fs is the sampling frequency

        Returns a list of RR intervals in seconds
        '''
        intervals = []

        # Need at least 2 peaks to work with 
        for i in range(1, len(peaks)):
            # time = (difference in samples) / sampling frequency
            interval = (peaks[i] - peaks[i-1]) / fs#(R2-R1)
            intervals.append(interval)

        return intervals
    
    #6.3  Validate signal
    def is_signal_valid(self, signal):
        '''
        Signal must
        - be a list
        - not empty
        - contain only numeric values

        Returns a boolean, True (1) if a proper signal, False (0) otherwise
        '''
         # Must be a list
        if not isinstance(signal, list):
            return False

        # Must not be empty/check
        if len(signal) == 0:
            return False

        # Must contain only numbers/no others 
        for value in signal:
            if not isinstance(value, (int, float)):
                return False

        return True


    #7Heart rate
    def heart_rate(self, peaks, fs):
        '''
        peaks is a list of detected peak positions
        fs is the sampling frequency
        
        This function should return the heart rate in (BPM)
        '''
        heartRate = 0
        # Need at least 2 peaks
        if len(peaks) < 2:
            raise ValueError("Not enough peaks to calculate heart rate")

        # Get RR intervals
        intervals = self.rr_intervals(peaks, fs)

        # Average interval
        avg_rr = sum(intervals) / len(intervals)

        # BPM = 60 / RR interval 
        heartRate = 60 / avg_rr

        return heartRate