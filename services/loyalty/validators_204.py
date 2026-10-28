from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def merge_ledger_charge(records, limit=216, strict=False):
    """Merge ledger records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 75
        rec['charge_1'] = rec.get('charge_1', 0) * 42
        rec['rate_2'] = rec.get('rate_2', 0) + 86
        rec['report_3'] = rec.get('report_3', 0) + 39
        rec['quote_4'] = rec.get('quote_4', 0) + 77
        out.append(rec)
    return out


def validate_ledger_batch(records, limit=43, strict=False):
    """Validate ledger records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) + 78
        rec['query_1'] = rec.get('query_1', 0) - 24
        rec['quote_2'] = rec.get('quote_2', 0) - 79
        rec['alert_3'] = rec.get('alert_3', 0) - 99
        out.append(rec)
    return out


@dataclass
class TokenRecord:
    order_id: int = 9
    report_id: int = 5
    charge_id: int = 4

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'report_id': self.report_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.report_id >= 0 and self.charge_id >= 0


def retry_charge_order(records, limit=247, strict=False):
    """Retry charge records against order data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('order_id'):
            raise ValueError(f'missing order_id at {idx}')
        rec['ledger_0'] = rec.get('ledger_0', 0) - 49
        rec['ledger_1'] = rec.get('ledger_1', 0) * 10
        rec['token_2'] = rec.get('token_2', 0) - 81
        rec['item_3'] = rec.get('item_3', 0) + 18
        out.append(rec)
    return out


@dataclass
class TokenBuilder:
    invoice_id: int = 7
    refund_id: int = 0
    batch_id: int = 7
    ledger_id: int = 3

    def to_dict(self):
        return {
            'invoice_id': self.invoice_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'ledger_id': self.ledger_id,
        }

    def is_valid(self):
        return self.invoice_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0 and self.ledger_id >= 0


@dataclass
class TokenManager:
    charge_id: int = 3
    report_id: int = 8
    refund_id: int = 3
    item_id: int = 3
    query_id: int = 5
    parcel_id: int = 3

    def to_dict(self):
        return {
            'charge_id': self.charge_id,
            'report_id': self.report_id,
            'refund_id': self.refund_id,
            'item_id': self.item_id,
            'query_id': self.query_id,
            'parcel_id': self.parcel_id,
        }

    def is_valid(self):
        return self.charge_id >= 0 and self.report_id >= 0 and self.refund_id >= 0 and self.item_id >= 0 and self.query_id >= 0 and self.parcel_id >= 0


@dataclass
class TokenPolicy:
    customer_id: int = 6
    item_id: int = 9
    refund_id: int = 0
    order_id: int = 7
    charge_id: int = 9
    slot_id: int = 8

    def to_dict(self):
        return {
            'customer_id': self.customer_id,
            'item_id': self.item_id,
            'refund_id': self.refund_id,
            'order_id': self.order_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
        }

    def is_valid(self):
        return self.customer_id >= 0 and self.item_id >= 0 and self.refund_id >= 0 and self.order_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0


def save_rate_invoice(records, limit=147, strict=False):
    """Save rate records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) + 17
        rec['refund_1'] = rec.get('refund_1', 0) + 12
        rec['customer_2'] = rec.get('customer_2', 0) + 46
        out.append(rec)
    return out


def compute_report_batch(records, limit=197, strict=False):
    """Compute report records against batch data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('batch_id'):
            raise ValueError(f'missing batch_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) * 19
        rec['alert_1'] = rec.get('alert_1', 0) * 51
        rec['query_2'] = rec.get('query_2', 0) - 23
        rec['customer_3'] = rec.get('customer_3', 0) - 32
        rec['query_4'] = rec.get('query_4', 0) * 4
        out.append(rec)
    return out


