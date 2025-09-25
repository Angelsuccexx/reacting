# backend/optimized_processor.py
import asyncio
import time
import psutil
from concurrent.futures import ThreadPoolExecutor
from threading import Lock
import numpy as np

class OptimizedPacketProcessor:
    def __init__(self, max_workers=2):  # Reduced for stability
        self.executor = ThreadPoolExecutor(max_workers=max_workers)
        self.batch_size = 25  # Smaller batches for memory efficiency
        self.packet_buffer = []
        self.buffer_lock = Lock()
        self.processing = False
        self.stats = {
            'packets_processed': 0,
            'batches_processed': 0,
            'avg_processing_time': 0
        }
    
    async def start_processing(self, analysis_callback):
        """Start the optimized batch processing loop"""
        self.processing = True
        self.analysis_callback = analysis_callback
        
        while self.processing:
            if len(self.packet_buffer) >= self.batch_size:
                start_time = time.time()
                
                # Get batch safely
                with self.buffer_lock:
                    batch = self.packet_buffer[:self.batch_size]
                    self.packet_buffer = self.packet_buffer[self.batch_size:]
                
                # Process batch in thread pool (non-blocking)
                future = self.executor.submit(self.process_batch_sync, batch)
                
                # Update stats
                processing_time = time.time() - start_time
                self.update_stats(len(batch), processing_time)
                
            # Adaptive sleep based on system load
            sleep_time = self.get_adaptive_sleep_time()
            await asyncio.sleep(sleep_time)
    
    def process_batch_sync(self, batch):
        """Synchronous batch processing for thread pool"""
        results = []
        for packet in batch:
            try:
                # Your existing analysis logic here
                result = self.analyze_packet(packet)
                results.append(result)
            except Exception as e:
                print(f"Error processing packet: {e}")
                continue
        
        # Send results back to main thread
        if self.analysis_callback:
            asyncio.run_coroutine_threadsafe(
                self.analysis_callback(results), 
                asyncio.get_event_loop()
            )
        
        return results
    
    def analyze_packet(self, packet_data):
        """Your existing packet analysis logic - adapt this"""
        # This should call your existing feature extraction and analysis
        # For now, placeholder - replace with your actual logic
        return {
            'timestamp': time.time(),
            'source_ip': packet_data.get('src_ip', ''),
            'dest_ip': packet_data.get('dst_ip', ''),
            'threat_detected': False,  # Your analysis here
            'confidence': 0.0
        }
    
    def add_packet(self, packet_data):
        """Add packet to buffer for batch processing"""
        with self.buffer_lock:
            self.packet_buffer.append(packet_data)
    
    def get_adaptive_sleep_time(self):
        """Adjust sleep time based on system load"""
        cpu_percent = psutil.cpu_percent(interval=0.1)
        memory_percent = psutil.virtual_memory().percent
        
        # Increase sleep time under high load
        if cpu_percent > 80 or memory_percent > 80:
            return 0.5  # Longer sleep
        elif cpu_percent > 60:
            return 0.2
        else:
            return 0.1  # Normal sleep
    
    def update_stats(self, batch_size, processing_time):
        """Update processing statistics"""
        self.stats['packets_processed'] += batch_size
        self.stats['batches_processed'] += 1
        self.stats['avg_processing_time'] = (
            self.stats['avg_processing_time'] * 0.9 + processing_time * 0.1
        )
    
    def stop_processing(self):
        """Stop the processing loop"""
        self.processing = False
        self.executor.shutdown(wait=True)

# Global processor instance
packet_processor = OptimizedPacketProcessor()