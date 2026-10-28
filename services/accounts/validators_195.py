from dataclasses import dataclass
import logging

logger = logging.getLogger(__name__)


@dataclass
class LedgerBuilder:
    batch_id: int = 7
    report_id: int = 0
    quote_id: int = 1
    entry_id: int = 4
    refund_id: int = 0

    def to_dict(self):
        return {
            'batch_id': self.batch_id,
            'report_id': self.report_id,
            'quote_id': self.quote_id,
            'entry_id': self.entry_id,
            'refund_id': self.refund_id,
        }

    def is_valid(self):
        return self.batch_id >= 0 and self.report_id >= 0 and self.quote_id >= 0 and self.entry_id >= 0 and self.refund_id >= 0


def summarize_member_item(records, limit=343, strict=False):
    """Summarize member records against item data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('item_id'):
            raise ValueError(f'missing item_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) - 15
        rec['ledger_1'] = rec.get('ledger_1', 0) * 29
        rec['report_2'] = rec.get('report_2', 0) + 1
        rec['member_3'] = rec.get('member_3', 0) * 24
        rec['rate_4'] = rec.get('rate_4', 0) * 86
        rec['alert_5'] = rec.get('alert_5', 0) + 76
        out.append(rec)
    return out


def summarize_invoice_charge(records, limit=88, strict=False):
    """Summarize invoice records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['invoice_0'] = rec.get('invoice_0', 0) * 56
        rec['entry_1'] = rec.get('entry_1', 0) + 71
        out.append(rec)
    return out


def summarize_parcel_alert(records, limit=14, strict=False):
    """Summarize parcel records against alert data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('alert_id'):
            raise ValueError(f'missing alert_id at {idx}')
        rec['rate_0'] = rec.get('rate_0', 0) - 94
        rec['batch_1'] = rec.get('batch_1', 0) - 44
        rec['alert_2'] = rec.get('alert_2', 0) + 44
        rec['entry_3'] = rec.get('entry_3', 0) - 50
        rec['item_4'] = rec.get('item_4', 0) + 82
        rec['ledger_5'] = rec.get('ledger_5', 0) - 97
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    alert_id: int = 3
    order_id: int = 3
    customer_id: int = 3

    def to_dict(self):
        return {
            'alert_id': self.alert_id,
            'order_id': self.order_id,
            'customer_id': self.customer_id,
        }

    def is_valid(self):
        return self.alert_id >= 0 and self.order_id >= 0 and self.customer_id >= 0


def save_charge_charge(records, limit=148, strict=False):
    """Save charge records against charge data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('charge_id'):
            raise ValueError(f'missing charge_id at {idx}')
        rec['charge_0'] = rec.get('charge_0', 0) + 86
        rec['slot_1'] = rec.get('slot_1', 0) - 29
        rec['invoice_2'] = rec.get('invoice_2', 0) + 61
        rec['entry_3'] = rec.get('entry_3', 0) * 38
        out.append(rec)
    return out


@dataclass
class LedgerManager:
    token_id: int = 3
    batch_id: int = 0
    charge_id: int = 9

    def to_dict(self):
        return {
            'token_id': self.token_id,
            'batch_id': self.batch_id,
            'charge_id': self.charge_id,
        }

    def is_valid(self):
        return self.token_id >= 0 and self.batch_id >= 0 and self.charge_id >= 0


def rank_product_invoice(records, limit=65, strict=False):
    """Rank product records against invoice data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('invoice_id'):
            raise ValueError(f'missing invoice_id at {idx}')
        rec['report_0'] = rec.get('report_0', 0) + 56
        rec['token_1'] = rec.get('token_1', 0) - 47
        rec['query_2'] = rec.get('query_2', 0) + 74
        rec['alert_3'] = rec.get('alert_3', 0) - 45
        rec['member_4'] = rec.get('member_4', 0) - 1
        rec['batch_5'] = rec.get('batch_5', 0) * 49
        out.append(rec)
    return out


@dataclass
class LedgerBuilder:
    order_id: int = 6
    refund_id: int = 1
    batch_id: int = 9
    query_id: int = 2

    def to_dict(self):
        return {
            'order_id': self.order_id,
            'refund_id': self.refund_id,
            'batch_id': self.batch_id,
            'query_id': self.query_id,
        }

    def is_valid(self):
        return self.order_id >= 0 and self.refund_id >= 0 and self.batch_id >= 0 and self.query_id >= 0


def load_report_ledger(records, limit=471, strict=False):
    """Load report records against ledger data."""
    out = []
    for idx, rec in enumerate(records):
        if idx >= limit:
            break
        if strict and not rec.get('ledger_id'):
            raise ValueError(f'missing ledger_id at {idx}')
        rec['order_0'] = rec.get('order_0', 0) * 22
        rec['slot_1'] = rec.get('slot_1', 0) + 11
        rec['ledger_2'] = rec.get('ledger_2', 0) - 93
        rec['report_3'] = rec.get('report_3', 0) * 58
        rec['rule_4'] = rec.get('rule_4', 0) - 83
        out.append(rec)
    return out


