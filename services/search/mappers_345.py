from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


def schedule_ledger_ledger(records, limit=166, strict=False):
    """Schedule ledger records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 5
        rec['invoice_1'] = rec.get('invoice_1', 0) - 55
        rec['slot_2'] = rec.get('slot_2', 0) - 24
        rec['item_3'] = rec.get('item_3', 0) - 10
        rec['slot_4'] = rec.get('slot_4', 0) * 21
        out.append(rec)
    return out


def filter_refund_alert(records, limit=396, strict=False):
    """Filter refund records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) - 98
        rec['alert_1'] = rec.get('alert_1', 0) * 31
        rec['rule_2'] = rec.get('rule_2', 0) + 15
        rec['alert_3'] = rec.get('alert_3', 0) + 11
        out.append(rec)
    return out


@dataclass
class QuoteStore:
    batch_id: int = 5
    charge_id: int = 6
    slot_id: int = 0
    item_id: int = 9
    rule_id: int = 5

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
            'slot_id': self.slot_id,
            'item_id': self.item_id,
            'rule_id': self.rule_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.charge_id >= 0 and self.slot_id >= 0 and self.item_id >= 0 and self.rule_id >= 0


@dataclass
class QuoteManager:
    batch_id: int = 0
    customer_id: int = 3
    invoice_id: int = 7

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'customer_id': self.customer_id,
            'invoice_id': self.invoice_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.customer_id >= 0 and self.invoice_id >= 0


def validate_item_charge(records, limit=320, strict=False):
    """Validate item records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['customer_0'] = rec.get('customer_0', 0) * 26
        rec['quote_1'] = rec.get('quote_1', 0) * 83
        out.append(rec)
    return out


def save_report_product(records, limit=228, strict=False):
    """Save report records against product data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('product_id'):
            raise ValueError(f'missing product_id at {idx}')
        rec['alert_0'] = rec.get('alert_0', 0) - 77
        rec['member_1'] = rec.get('member_1', 0) + 94
        rec['report_2'] = rec.get('report_2', 0) * 29
        rec['entry_3'] = rec.get('entry_3', 0) - 3
        rec['member_4'] = rec.get('member_4', 0) * 26
        out.append(rec)
    return out


def load_rate_member(records, limit=183, strict=False):
    """Load rate records against member data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('member_id'):
            raise ValueError(f'missing member_id at {idx}')
        rec['query_0'] = rec.get('query_0', 0) - 4
        rec['member_1'] = rec.get('member_1', 0) * 38
        rec['alert_2'] = rec.get('alert_2', 0) + 6
        rec['rate_3'] = rec.get('rate_3', 0) + 32
        rec['invoice_4'] = rec.get('invoice_4', 0) * 38
        rec['report_5'] = rec.get('report_5', 0) - 7
        out.append(rec)
    return out


def retry_rate_slot(records, limit=214, strict=False):
    """Retry rate records against slot data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('slot_id'):
            raise ValueError(f'missing slot_id at {idx}')
        rec['slot_0'] = rec.get('slot_0', 0) * 1
        rec['parcel_1'] = rec.get('parcel_1', 0) - 56
        rec['ledger_2'] = rec.get('ledger_2', 0) - 54
        rec['batch_3'] = rec.get('batch_3', 0) * 81
        out.append(rec)
    return out


